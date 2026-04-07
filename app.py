from flask import Flask, render_template, request, jsonify, session, redirect, send_file
from werkzeug.security import generate_password_hash, check_password_hash
from flask import session, redirect, url_for
from flask_cors import CORS
from werkzeug.utils import secure_filename
import mysql.connector
import os
import uuid
import json

from ai_engine import analyze_voice
from report_generator import generate_forensic_report


app = Flask(__name__)
app.secret_key = "audioshield_secret_2026"
CORS(app)

UPLOAD_FOLDER = "uploads"
PLOT_FOLDER = "static/plots"
REPORT_FOLDER = "reports"

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(REPORT_FOLDER, exist_ok=True)
os.makedirs(PLOT_FOLDER, exist_ok=True)

ALLOWED_EXTENSIONS = {'mp3', 'wav', 'ogg', 'flac'}

# 🔹 Database Configuration function to ensure a fresh connection
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Sree#1234", 
        database="audioshield_db"
    )
def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# ==========================================
# ROUTES
# ==========================================

# 🔹 ROUTE: HOME PAGE
@app.route("/")
def home():
    return render_template("index.html")

# 🔹 ROUTE: REGISTER PAGE
@app.route("/register")
def register_page():
    return render_template("register.html")
# 🔹 ROUTE: LOGIN PAGE
@app.route("/login")
def login_page():
    return render_template("login.html")
#
# 🔹 ROUTE: UPLOAD AUDIO PAGE
@app.route("/upload_audio")
def upload_page():
    if "user_id" not in session:
        return redirect("/login")
    return render_template("upload_audio.html")
@app.route("/about")
def about():
    return render_template("about_project.html")
@app.route("/accuracy")
def accuracy():
    # with open("model_metrics.json") as f:
    #     metrics = json.load(f)
    # return render_template("accuracy.html", metrics=metrics)
    try:
        with open("model_metrics.json") as f:
            metrics = json.load(f)
    except:
        metrics = {}
    return render_template("accuracy.html", metrics=metrics)

# ==========================================
# REGISTER USER
# ==========================================
  
# 🔹 API: REGISTER FORM SUBMIT
@app.route("/register_user", methods=["POST"])
def register_user():
    data = request.get_json()
    username = data.get("username")
    email = data.get("email")
    # password = data.get("password")
    raw_password = data.get("password")
    hashed_password = generate_password_hash(raw_password)


    db = get_db_connection()
    cursor = db.cursor()

    try:
        query = "INSERT INTO users (username, email, password) VALUES (%s, %s, %s)"
        values = (username, email, hashed_password)
        cursor.execute(query, values)
        db.commit()
        return jsonify({"message": "Registration successful", "status": "success"})

    except mysql.connector.Error as err:
        # Check if it's a duplicate entry error
        if err.errno == 1062:
            return jsonify({"message": "Email already exists", "status": "error"})
        return jsonify({"message": str(err), "status": "error"})
    
    finally:
        cursor.close()
        db.close()

# ==========================================
# LOGIN USER
# ==========================================

# 🔹 API: LOGIN CHECK
@app.route("/login_user", methods=["POST"])
def login_user():
    data = request.get_json()
    email = data.get("email")
    password = data.get("password")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True) # Use dictionary=True for easy reading

    # Check if user exists with matching email AND password
    # query = "SELECT * FROM users WHERE email = %s AND password = %s"
    # cursor.execute(query, (email, password))
    # user = cursor.fetchone()
    # Get user by email only
    query = "SELECT * FROM users WHERE email = %s"
    cursor.execute(query, (email,))
    user = cursor.fetchone()

    if user and check_password_hash(user["password"], password):
        session["user_id"] = user["user_id"]
        session["username"] = user["username"]
        return jsonify({"status": "success", "message": "Login successful"})
    else:
        return jsonify({"status": "error", "message": "Invalid credentials"})


    # cursor.close()
    # db.close()

    # if user:
    #     #storing session
    #     session["user_id"] = user["user_id"]
    #     session["username"] = user["username"]
    #     return jsonify({"status": "success", "message": "Login successful"})
    # else:
    #     return jsonify({"status": "error", "message": "Invalid credentials"})


# ==========================================
# PROCESS AUDIO
# ==========================================

@app.route("/process_audio", methods=["POST"])
def process_audio():

    user_id = session.get("user_id")
    if not user_id:
        return jsonify({"status": "error", "message": "Login required"})

    file = request.files.get("audio_file")

    if not file or file.filename == "":
        return jsonify({"status": "error", "message": "No file uploaded"})

    if not allowed_file(file.filename):
        return jsonify({"status": "error", "message": "Invalid file type"})

    db = None
    cursor = None

    try:
        # Save file
        unique_name = str(uuid.uuid4()) + "_" + secure_filename(file.filename)
        file_path = os.path.join(UPLOAD_FOLDER, unique_name)
        file.save(file_path)

        # DB connection
        db = get_db_connection()
        cursor = db.cursor()

        # Insert audio record
        cursor.execute(
            "INSERT INTO audio_files (user_id, file_name) VALUES (%s, %s)",
            (user_id, unique_name)
        )
        db.commit()
        audio_id = cursor.lastrowid

        # Run AI
        ai_results = analyze_voice(file_path,audio_id)
        # fake_reason = ai_results["fake_reason"]
        # forensic_metrics = ai_results["forensic_metrics"]


        if ai_results["status"] != "success":
            return jsonify(ai_results)
        metrics=ai_results.get("forensic_metrics", {})
        # Insert result
        cursor.execute("""
            INSERT INTO results (user_id, audio_id, prediction, confidence,fake_reason,pitch_variation, energy_variation, spectral_flatness)
            VALUES (%s, %s, %s, %s,%s,%s,%s,%s)
        """, (
            user_id,
            audio_id,
            ai_results["verdict"],
            ai_results["confidence"],
            ai_results["fake_reason"],
            metrics.get("pitch_variation", 0.0),
            metrics.get("energy_variation", 0.0),
            metrics.get("spectral_flatness", 0.0)
        ))

        db.commit()
        result_id = cursor.lastrowid

        return jsonify({
            "status": "success",
            "verdict": ai_results["verdict"],
            "confidence": float(ai_results["confidence"]),
            "real_percent": ai_results["real_percent"],
            "fake_percent": ai_results["fake_percent"],
            "fake_reason": ai_results["fake_reason"],
            "forensic_metrics": ai_results["forensic_metrics"],
            "report_id": result_id
        })

    except Exception as e:
        print("SERVER ERROR:", e)
        return jsonify({"status": "error", "message": "Internal server error"})

    finally:
        if cursor:
            cursor.close()
        if db:
            db.close()

# @app.route("/process_audio", methods=["POST"])
# def process_audio():
#     print("PROCESS AUDIO ROUTE HIT")
#     if "user_id" not in session:
#         return jsonify({"status": "error", "message": "Session expired"})

#     file = request.files.get("audio_file")
#     if file.filename == "":
#         return jsonify({"status": "error", "message": "No file selected"})
#     if not file:
#         return jsonify({"status": "error", "message": "No file uploaded"})

#     if not allowed_file(file.filename):
#         return jsonify({"status": "error", "message": "Invalid file type"})

#     db = get_db_connection()
#     cursor = db.cursor()

#     try:
#         user_id = session["user_id"]
#         if not user_id:
#             return jsonify({"status": "error", "message": "Login required"})
    
#         # Secure unique filename
#         unique_name = str(uuid.uuid4()) + "_" + secure_filename(file.filename)
#         file_path = os.path.join(UPLOAD_FOLDER, unique_name)
#         file.save(file_path)

#         # Save to audio_files table
#         cursor.execute(
#             "INSERT INTO audio_files (user_id, file_name) VALUES (%s, %s)",
#             (user_id, unique_name)
#         )
#         db.commit()
#         audio_id = cursor.lastrowid

#         # Run AI engine
#         ai_results = analyze_voice(file_path)

#         if ai_results["status"] != "success":
#             return jsonify(ai_results)

#         # Save to results table
#         cursor.execute("""
#             INSERT INTO results (user_id, audio_id, prediction, confidence)
#             VALUES (%s, %s, %s, %s)
#         """, (
#             user_id,
#             audio_id,
#             ai_results["verdict"],
#             ai_results["confidence"]
#         ))
#         db.commit()

#         result_id = cursor.lastrowid

#         return jsonify({
#             "status": "success",
#             "verdict": ai_results["verdict"],
#             "confidence": ai_results["confidence"],
#             "real_percent": ai_results["real_percent"],
#             "fake_percent": ai_results["fake_percent"],
#             "report_id": result_id
#         })
            
#     except Exception as e:
#         db.rollback()
#         print("Server Error:", e)
#         return jsonify({"status": "error", "message": "Processing failed"})
#     finally:
#         cursor.close()
#         db.close()


    # print("ROUTE HIT")

    # file = request.files.get("audio_file")

    # if not file:
    #     return jsonify({"status": "error", "message": "No file received"})

    # return jsonify({
    #     "status": "success",
    #     "verdict": "REAL",
    #     "confidence": 91,
    #     "real_percent": 91,
    #     "fake_percent": 9,
    #     "report_id": 1
    # })


# ==========================================
# DOWNLOAD REPORT
# ==========================================
@app.route("/download_report/<int:report_id>")
def download_report(report_id):

    if "user_id" not in session:
        return redirect("/login")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        cursor.execute("""
            SELECT r.*, a.file_name, u.username
            FROM results r
            JOIN audio_files a ON r.audio_id = a.audio_id
            JOIN users u ON r.user_id = u.user_id
            WHERE r.result_id = %s
        """, (report_id,))

        report_data = cursor.fetchone()

        if not report_data:
            return "Report not found", 404

        # Map fields for PDF generator
        pdf_data = {
            "user_id": report_data["username"],
            "audio_id": report_data["audio_id"],
            "prediction": report_data["prediction"],
            "confidence": report_data["confidence"],
            "fake_reason": report_data.get("fake_reason", "No anomalies detected"),
            "waveform_path": f"static/plots/wave_{report_data['audio_id']}.png",
            "spectrogram_path": f"static/plots/spec_{report_data['audio_id']}.png",
            "forensic_metrics": {
                "pitch_variation": report_data.get("pitch_variation")or 0.0,
                "energy_variation": report_data.get("energy_variation") or 0.0,
                "spectral_flatness": report_data.get("spectral_flatness") or 0.0
            }
        }

        pdf_path = generate_forensic_report(pdf_data)

        if os.path.exists(pdf_path):
            return send_file(pdf_path, as_attachment=True)
        else:
            return "PDF generation failed", 500

    except Exception as e:
        print("Download Error:", e)
        return "Internal Server Error", 500
    finally:
        cursor.close()
        db.close()


#----dashboard route
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    db = get_db_connection()
    cursor = db.cursor(dictionary=True)

    try:
        user_id = session["user_id"]

        cursor.execute("""
            SELECT 
                r.result_id,
                r.audio_id,
                a.file_name,
                r.prediction,
                r.confidence,
                r.processed_at,
                 r.pitch_variation,
                 r.energy_variation,
                    r.spectral_flatness,
                       r.fake_reason      
            FROM results r
            JOIN audio_files a ON r.audio_id = a.audio_id
            WHERE r.user_id = %s
            ORDER BY r.processed_at DESC
        """, (user_id,))

        history = cursor.fetchall()

        return render_template(
            "dashboard.html",
            username=session.get("username","Agent"),
            history=history,
            total_files=len(history),
            real_count=sum(1 for r in history if r["prediction"] == "REAL"),
            fake_count=sum(1 for r in history if r["prediction"] == "DEEPFAKE")
        )

    finally:
        cursor.close()

        db.close()



# ==========================================
# RUN APP
# ==========================================
if __name__ == "__main__":
    app.run(debug=True)

# @app.route("/process_audio", methods=["POST"])
# def process_audio():
#     # 1. Check if User is Logged In (Needed for user_id)
#     if "user_id" not in session:
#         return jsonify({"status": "error", "message": "Session expired. Please login."})

#     # 2. Get the File from the Request
#     file = request.files.get('audio_file')
#     if not file:
#         return jsonify({"status": "error", "message": "No file received by server."})

#     db = get_db_connection()
#     cursor = db.cursor()

#     try:
#         user_id = session["user_id"]
#         filename = file.filename
        
#         # 3. Physical Storage
#         # Save file to 'uploads' folder
#         file_path = os.path.join('uploads', filename)
#         file.save(file_path)

#         # 4. DATABASE SYNC: audio_files table
#         # We insert the user_id and filename into your existing schema
#         sql = "INSERT INTO audio_files (user_id, file_name) VALUES (%s, %s)"
#         cursor.execute(sql, (user_id, filename))
        
#         # Commit to MySQL so the data actually appears in the table
#         db.commit()
        
#         # Get the ID created by the database
#         new_audio_id = cursor.lastrowid
#         print(f"SUCCESS: File {filename} saved to DB with ID {new_audio_id}")

#         # 5. Placeholder for Computation (We will add CNN/BiLSTM later)
#         # For now, we return a success message so the JS knows it worked
#         return jsonify({
#             "status": "success", 
#             "message": "File synced to database successfully",
#             "audio_id": new_audio_id,
#             "verdict": "SYNC COMPLETE", # Temporary result
#             "confidence": 100
#         })

#     except Exception as e:
#         db.rollback()
#         print(f"DB Error: {str(e)}")
#         return jsonify({"status": "error", "message": "Database sync failed"})
    
#     finally:
#         cursor.close()
#         db.close()

# @app.route("/process_audio", methods=["POST"])
# def process_audio():
#     # 1. Session Check
#     if "user_id" not in session:
#         return jsonify({"status": "error", "message": "Session expired. Please login."})

#     # 2. File and Validation Check
#     file = request.files.get('audio_file')
#     if not file:
#         return jsonify({"status": "error", "message": "No file received by server."})
    
#     # NEW: Validate file extension (e.g., block PDF/JPG)
#     if not allowed_file(file.filename):
#         return jsonify({"status": "error", "message": "Invalid file type. Please upload a valid audio file (WAV, MP3, etc.)."})

#     db = get_db_connection()
#     cursor = db.cursor()

#     try:
#         user_id = session["user_id"]
#         filename = file.filename
#         file_path = os.path.join('uploads', filename)
#         file.save(file_path)

#         # 3. DATABASE SYNC: audio_files table
#         sql = "INSERT INTO audio_files (user_id, file_name) VALUES (%s, %s)"
#         cursor.execute(sql, (user_id, filename))
#         db.commit()
#         new_audio_id = cursor.lastrowid

#         # 4. TRIGGER AI ENGINE (The Deep Learning Computation)
#         from ai_engine import analyze_voice
#         ai_results = analyze_voice(file_path) 

#         # 5. SAVE RESULT TO DB
#         # This inserts into your 'results' table so you can generate a report later
#         # 2. SAVE TO RESULTS TABLE (Connects to your MySQL 'results' table)
#         cursor.execute("""
#             INSERT INTO results (user_id, audio_id, prediction, confidence) 
#             VALUES (%s, %s, %s, %s)
#         """, (session['user_id'], audio_id, ai_results['verdict'], ai_results['confidence']))
#         db.commit()
#         report_id = cursor.lastrowid

#         # 6. RETURN COMPLETE DATA FOR THE DASHBOARD & CHART
#         return jsonify({
#             "status": "success",
#             "verdict": ai_results['verdict'],
#             "confidence": ai_results['confidence'],
#             "real_percent": ai_results['real_percent'],
#             "fake_percent": ai_results['fake_percent'],
#             "report_id": report_id
#         })

#     except Exception as e:
#         db.rollback()
#         print(f"Server Error: {str(e)}")
#         return jsonify({"status": "error", "message": "Analysis failed on server."})
    
#     finally:
#         cursor.close()
#         db.close()

# Ensure you import your custom generator from the other file

# @app.route("/download_report/<int:report_id>")
# def download_report(report_id):
#     db = get_db_connection()
#     # Using dictionary=True makes it easy to pass 'report_data' to the generator
#     cursor = db.cursor(dictionary=True)
    
#     try:
#         # 1. Fetch the specific result and user metadata
#         query = "SELECT * FROM results WHERE id = %s"
#         cursor.execute(query, (report_id,))
#         report_data = cursor.fetchone()
        
#         if report_data:
#             # 2. Add image paths to the data dictionary
#             # These paths must match where ai_engine.py saved the plots
#             report_data['waveform_path'] = f"static/plots/wave_{report_data['audio_id']}.png"
#             report_data['spectrogram_path'] = f"static/plots/spec_{report_data['audio_id']}.png"
            
#             # 3. Call the generator and serve the file
#             pdf_path = generate_forensic_report(report_data)
            
#             # Check if file exists before sending to avoid server crash
#             if os.path.exists(pdf_path):
#                 return send_file(pdf_path, as_attachment=True)
#             else:
#                 return "Physical PDF file was not generated.", 500
                
#         return "Report data not found in database.", 404

#     except Exception as e:
#         print(f"PDF Download Error: {e}")
#         return "Internal Server Error during PDF generation.", 500
#     finally:
#         cursor.close()
#         db.close()
# if __name__ == "__main__":
#     app.run(debug=True)


#----------------------------------------
#dashboard route
#-----------------------------------------
