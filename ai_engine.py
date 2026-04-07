import librosa
import numpy as np
import os
import matplotlib.pyplot as plt
import librosa.display
import keras
import matplotlib
matplotlib.use("Agg")   # Non-GUI backend


# =====================================================
# LOAD TRAINED MODEL
# =====================================================

MODEL_PATH = os.path.join(os.path.dirname(__file__), "deepfake_model.h5")
model = keras.models.load_model(MODEL_PATH)

# ==========================================
# CREATE PLOT FOLDER SAFELY
# ==========================================
PLOT_FOLDER = "static/plots"
os.makedirs(PLOT_FOLDER, exist_ok=True)

# =====================================================
# FEATURE EXTRACTION (Same as training)
# =====================================================
def extract_features(file_path, max_len=128):
    audio, sr = librosa.load(file_path, sr=16000)

    mel = librosa.feature.melspectrogram(
        y=audio,
        sr=sr,
        n_mels=128
    )

    mel_db = librosa.power_to_db(mel, ref=np.max)

    # Fix length
    if mel_db.shape[1] < max_len:
        pad_width = max_len - mel_db.shape[1]
        mel_db = np.pad(mel_db, ((0, 0), (0, pad_width)))
    else:
        mel_db = mel_db[:, :max_len]
    # Normalize (same scale as training)
    mel_db = (mel_db - np.mean(mel_db)) / (np.std(mel_db) + 1e-6)

    return mel_db, audio, sr

# ==========================================
# SAVE FORENSIC VISUALIZATIONS
# ==========================================
def save_forensic_plots(y, sr, mel_spec,audio_id):
    wave_path = os.path.join(PLOT_FOLDER, f"wave_{audio_id}.png")
    spec_path = os.path.join(PLOT_FOLDER, f"spec_{audio_id}.png")
   # audio_id = str(uuid.uuid4())
    # ---- Waveform ----
    # wave_path = os.path.join(PLOT_FOLDER, f"wave_{audio_id}.png")
    plt.figure(figsize=(8, 2))
    librosa.display.waveshow(y, sr=sr)
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(wave_path, bbox_inches="tight", transparent=True)
    plt.close()

    # ---- Mel Spectrogram ----
   
    plt.figure(figsize=(8, 2))
    librosa.display.specshow(mel_spec, sr=sr,x_axis="time", y_axis="mel")
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(spec_path, bbox_inches="tight", transparent=True)
    plt.close()

    return wave_path, spec_path


# ==========================================
# PREPARE HYBRID MODEL INPUTS
# ==========================================
def prepare_neural_inputs(mel_spec):
    # CNN input → (1, 128, 128, 1)
    cnn_input = mel_spec[np.newaxis, ..., np.newaxis]

    # LSTM input → (1, 128, 128)
    lstm_input = mel_spec.T[np.newaxis, ...]

    return cnn_input, lstm_input


#-------------------------------------------------
#fake voice reason analysis(ai or human imitation))
#--------------------------------------------------
def analyze_fake_reason(y, sr):

    # 1. Pitch variation
    pitches, magnitudes = librosa.piptrack(y=y, sr=sr)
    pitch_values = pitches[pitches > 0]

    
    if len(pitch_values) > 0:
        pitch_variation = np.std(pitch_values)
    else:
        pitch_variation = 0

    # 2. Energy variation
    rms = librosa.feature.rms(y=y)
    energy_variation = np.std(rms)

    # 3. Spectral flatness
    flatness = float(np.mean(librosa.feature.spectral_flatness(y=y)))
    # Normalize metrics to 0-100 scale
    # pitch_score = min(100, pitch_variation//5)
    # pitch_score = np.interp(pitch_variation, [0, 200], [0, 100])
    # 1. Clean pitch using YIN (better for speech)
    # try:
    #     yin_pitch = librosa.yin(y, fmin=80, fmax=400, sr=sr)
    #     pitch_variation = float(np.std(yin_pitch))
    # except:
    #     pitch_variation = 0
    # pitch_score = (pitch_variation / 20) * 100
    # ----- Pitch Variation via YIN -----
    try:
        yin_pitch = librosa.yin(y, fmin=80, fmax=400, sr=sr)
        raw_pitch_variation = float(np.std(yin_pitch))
    except:
        raw_pitch_variation = 0

    # Normalize pitch variation to 0–100
    pitch_variation = min(100, (raw_pitch_variation / 50) * 100)
    pitch_score = max(0, min(100, pitch_variation))
    energy_score = min(100, energy_variation * 1000)
    flatness_score = min(100, flatness * 100)

    # Heuristic scoring
    ai_score = 0
    human_score = 0

    # AI clones usually smoother pitch
    if pitch_variation < 30:
        ai_score += 1
    else:
        human_score += 1

    # AI clones usually more stable energy
    if energy_variation < 0.02:
        ai_score += 1
    else:
        human_score += 1

    # AI voices usually less noisy
    if flatness < 0.15:
        ai_score += 1
    else:
        human_score += 1
    

    if ai_score > human_score:
        final_reason = "AI_CLONED"
    else:
        final_reason = "HUMAN_IMITATION"
    metrics = {
        "pitch_variation": float(round(pitch_score, 2)),
        "energy_variation": float(round(energy_score, 2)),
        "spectral_flatness": float(round(flatness_score, 2))
    }

    return final_reason, metrics  

# ==========================================
# MAIN FORENSIC ENGINE
# ==========================================
def analyze_voice(file_path,audio_id):

    try:


        # -----------------------------
        # Extract Features
        # -----------------------------
        mel_spec, y, sr = extract_features(file_path)

        # -----------------------------
        # Prepare Hybrid Inputs
        # -----------------------------
        cnn_input, lstm_input = prepare_neural_inputs(mel_spec)

        # -----------------------------
        # Predict
        # -----------------------------
        prediction = float(model.predict([cnn_input, lstm_input], verbose=0)[0][0])

        confidence = (prediction * 100)

        if prediction > 0.5:
            verdict = "DEEPFAKE"
            fake_percent = confidence
            real_percent = 100 - confidence
        else:
            verdict = "REAL"
            real_percent = 100-confidence
            fake_percent = confidence
            confidence=real_percent
        # 4. Forensic Metrics (Run for EVERY audio to populate DB/Reports)
        source_reason, forensic_metrics = analyze_fake_reason(y, sr)
        # Clamp values
        real_percent = max(0, min(100, real_percent))
        fake_percent = max(0, min(100, fake_percent))
        confidence = max(0, min(100, confidence))
    
        # -----------------------------
        # Fake Source Analysis
        # -----------------------------
        if verdict == "DEEPFAKE":
            fake_reason = source_reason
        else:
            fake_reason = "AUTHENTIC"
            

        # -----------------------------
        # Save Visual Evidence
        # -----------------------------
        wave_path, spec_path = save_forensic_plots(y, sr, mel_spec,audio_id)

        # -----------------------------
        # Return Response
        # -----------------------------
        return {
            "status": "success",
            "verdict": verdict,
            "confidence": float(round(confidence, 2)),
            "real_percent": float(round(real_percent, 2)),
            "fake_percent": float(round(fake_percent, 2)),
            "fake_reason": fake_reason,
            "forensic_metrics": forensic_metrics,
            "architecture": "CNN + BiLSTM Hybrid",
            "plots": {
                "waveform": wave_path,
                "spectrogram": spec_path
            }
        }

    except Exception as e:
        print("Hybrid AI Error:", e)
        return {
            "status": "error",
            "message": "Audio processing failed"
        }
    


# def analyze_voice(file_path):
#     return {
#         "status": "success",
#         "verdict": "AUTHENTIC",
#         "confidence": 92.4,
#         "real_percent": 92.4,
#         "fake_percent": 7.6
#     }
