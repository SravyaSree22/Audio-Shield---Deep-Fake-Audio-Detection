**Youtube Demo Video Link: https://youtu.be/JQrr2LmAWEs?si=kv2Cll23_GyEZG7n**

# AudioShield: AI-Powered Deepfake Audio Detection System

![AudioShield Logo](static/images/logo.png)

A cutting-edge web application that leverages artificial intelligence to detect deepfake audio and voice cloning attempts. AudioShield combines deep learning with forensic audio analysis to provide users with high-confidence verdicts on the authenticity of voice recordings.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python Version](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![Flask](https://img.shields.io/badge/Flask-2.x-white.svg)](https://flask.palletsprojects.com/)

---

## 📋 Table of Contents

- [Overview](#overview)
- [Key Features](#key-features)
- [Technology Stack](#technology-stack)
- [Installation](#installation)
- [Quick Start](#quick-start)
- [Project Structure](#project-structure)
- [API Endpoints](#api-endpoints)
- [Model Architecture](#model-architecture)
- [Model Performance](#model-performance)
- [Database Schema](#database-schema)
- [Configuration](#configuration)
- [Security](#security)
- [Usage Guide](#usage-guide)
- [Troubleshooting](#troubleshooting)
- [Contributing](#contributing)
- [License](#license)

---

## Overview

AudioShield is a production-ready deepfake audio detection system built with Flask and powered by a hybrid CNN+LSTM neural network. The system analyzes voice recordings and provides:

- **Authenticity Verdict**: Classifies audio as REAL or DEEPFAKE
- **Confidence Score**: 0-100% reliability metric
- **Forensic Analysis**: Identifies specific deepfake characteristics
- **Visual Evidence**: Waveforms and mel-spectrograms for analysis
- **PDF Reports**: Downloads detailed forensic certificates
- **User Dashboard**: Personal analysis history and statistics

### What is Deepfake Audio?

Deepfake audio refers to synthetically generated or manipulated voice recordings created using advanced AI techniques. These can range from AI-cloned voices to human imitation attempts. AudioShield identifies these synthetic origins with 91.67% accuracy.

---

## 🎯 Key Features

### 1. **Advanced Audio Analysis**
- Hybrid CNN+LSTM neural network architecture
- Mel-spectrogram feature extraction (128 bands)
- Real-time audio processing
- Support for multiple formats: MP3, WAV, OGG, FLAC

### 2. **User Authentication & Security**
- Secure user registration with email validation
- Password hashing with Werkzeug security
- Session-based authentication
- Protected routes and endpoints

### 3. **Forensic Detection**
- **AI Clone Detection**: Identifies computationally generated voices
- **Human Imitation Detection**: Flags human voice mimicry
- **Acoustic Analysis**: Measures pitch variation, energy variation, and spectral flatness
- **Confidence Scoring**: Quantifies detection reliability

### 4. **Data Visualization**
- Waveform plots for audio amplitude analysis
- Mel-spectrogram visualizations for frequency analysis
- Real-time scanning animations
- Dynamic confidence meters

### 5. **Personal Dashboard**
- Audio analysis history
- Statistics and metrics
- Detailed results table with sorting/filtering
- One-click PDF report downloads

### 6. **Professional Reporting**
- PDF forensic certificates with analysis results
- Technical metrics and visualizations
- Digital verification records
- ReportLab-based document generation

### 7. **Model Performance Transparency**
- Publically viewable accuracy metrics
- Confusion matrix and F1-scores
- Training history and validation data
- Model performance page

---

## 🛠 Technology Stack

### Backend
| Layer | Technology | Purpose |
|-------|-----------|---------|
| **Web Framework** | Flask 2.x | Request routing and server |
| **Database** | MySQL | User & results persistence |
| **Database Driver** | mysql-connector-python | MySQL connectivity |
| **CORS** | Flask-CORS | Cross-origin requests |
| **Security** | Werkzeug | Password hashing & utilities |

### AI/ML & Audio Processing
| Component | Technology | Purpose |
|-----------|-----------|---------|
| **Deep Learning** | TensorFlow/Keras | Neural network inference |
| **Audio Processing** | librosa | Feature extraction & preprocessing |
| **Numerical Computing** | NumPy | Array operations |
| **Signal Processing** | SciPy (via librosa) | Audio signal analysis |
| **Visualization** | matplotlib | Plot generation |

### Frontend
| Component | Technology |
|-----------|-----------|
| **Markup** | HTML5 |
| **Styling** | CSS3 (Cyber/Neon Theme) |
| **Scripting** | JavaScript ES6+ |
| **UI Effects** | CSS animations & transitions |

### Reporting & Utilities
| Component | Technology | Purpose |
|-----------|-----------|---------|
| **PDF Generation** | ReportLab | Professional document creation |
| **File Handling** | UUID | Secure file naming |
| **Timestamps** | datetime | Result tracking |

---

## 📦 Installation

### Prerequisites
- **Python**: 3.8 or higher
- **MySQL Server**: 5.7+ installed and running
- **pip**: Python package manager
- **Git**: For version control

### Step 1: Clone the Repository
```bash
git clone https://github.com/yourusername/audio_shield.git
cd audio_shield
```

### Step 2: Create Virtual Environment
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# Linux/macOS
python3 -m venv .venv
source .venv/bin/activate
```

### Step 3: Install Dependencies
```bash
pip install -r requirements.txt
```

**Key Packages Installed:**
- Flask==2.3.0
- mysql-connector-python==8.0.33
- tensorflow==2.13.0
- librosa==0.10.0
- numpy==1.24.0
- matplotlib==3.7.0
- reportlab==4.0.4
- werkzeug==2.3.0
- Flask-Cors==4.0.0

### Step 4: Database Setup

#### Create Database
```bash
# Login to MySQL
mysql -u root -p

# Execute SQL script
source create_audioshield_db.sql;
```

Or directly using the script:
```bash
mysql -u root -p < create_audioshield_db.sql
```

#### Verify Database Creation
```sql
SHOW DATABASES;
USE audioshield_db;
SHOW TABLES;
```

### Step 5: Configure Application
Edit `app.py` and update database credentials if needed:
```python
# Database Configuration
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',
    'password': 'Sree#1234',  # Change this!
    'database': 'audioshield_db'
}
```

**⚠️ Security Note**: Store credentials in environment variables for production:
```python
import os
DB_CONFIG = {
    'host': os.getenv('DB_HOST', 'localhost'),
    'user': os.getenv('DB_USER', 'root'),
    'password': os.getenv('DB_PASSWORD'),
    'database': os.getenv('DB_NAME', 'audioshield_db')
}
```

### Step 6: Verify Installation
```bash
python check_env.py
```

This script validates that all dependencies are correctly installed.

---

## 🚀 Quick Start

### Start the Application
```bash
# Activate virtual environment first
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/macOS

# Run Flask app
python app.py
```

### Access the Application
Open your browser and navigate to:
```
http://localhost:5000
```

### First Steps
1. **Register** a new account on the `/register` page
2. **Login** with your credentials
3. Go to **Upload Audio** page
4. Drag & drop an audio file (MP3, WAV, OGG, FLAC)
5. Click **Analyze** and wait for results
6. View results with confidence score and forensic metrics
7. Download PDF report for detailed analysis

---

## 📁 Project Structure

```
audio_shield/
├── app.py                          # Main Flask application
├── ai_engine.py                    # ML model & feature extraction
├── report_generator.py             # PDF report generation
├── check_env.py                    # Environment validation script
├── requirements.txt                # Python dependencies
├── create_audioshield_db.sql       # Database schema
├── deepfake_model.h5               # Trained Keras/TensorFlow model
├── model_metrics.json              # Model performance metrics
│
├── templates/                      # HTML templates
│   ├── index.html                  # Home page (landing)
│   ├── register.html               # User registration form
│   ├── login.html                  # User login form
│   ├── upload_audio.html           # Audio upload & analysis interface
│   ├── dashboard.html              # User dashboard with history
│   ├── about_project.html          # Project information page
│   └── accuracy.html               # Model performance metrics
│
├── static/                         # Frontend assets
│   ├── css/
│   │   ├── style.css               # Main stylesheet
│   │   ├── login.css               # Login page styles
│   │   ├── register.css            # Registration page styles
│   │   ├── upload_audio.css        # Upload interface styles
│   │   ├── dashboard.css           # Dashboard styles
│   │   ├── about_project.css       # About page styles
│   │   └── accuracy.css            # Accuracy page styles
│   │
│   ├── js/
│   │   ├── login.js                # Login form validation
│   │   ├── register.js             # Registration form validation
│   │   ├── upload_audio.js         # Upload & analysis logic
│   │   └── dashboard.js            # Dashboard interactions
│   │
│   ├── images/                     # Logo & assets
│   └── plots/                      # Generated visualizations
│
├── uploads/                        # User uploaded audio files
├── reports/                        # Generated PDF reports
├── __pycache__/                    # Python cache (auto-generated)
└── README.md                       # This file
```

---

## 🔌 API Endpoints

### Authentication Routes

#### Register User
```http
POST /register
Content-Type: application/json

{
  "username": "john_doe",
  "email": "john@example.com",
  "password": "SecurePass123!"
}

Response: 200 OK - Redirects to login
Response: 400 Bad Request - Invalid input
```

#### Login User
```http
POST /login
Content-Type: application/json

{
  "email": "john@example.com",
  "password": "SecurePass123!"
}

Response: 200 OK - Session created, redirects to dashboard
Response: 401 Unauthorized - Invalid credentials
```

#### Logout
```http
GET /logout

Response: 200 OK - Session cleared
```

### Analysis Routes

#### Get Upload Page
```http
GET /upload_audio

Response: 200 OK - HTML form (requires authentication)
```

#### Process Audio File
```http
POST /process_audio
Content-Type: multipart/form-data

Form Data:
  - audio_file: <binary audio file>

Response: 200 OK
{
  "prediction": "DEEPFAKE",
  "confidence": 92.5,
  "fake_reason": "AI_CLONED",
  "forensic_metrics": {
    "pitch_variation": 15.3,
    "energy_variation": 0.018,
    "spectral_flatness": 0.12
  },
  "result_id": "uuid-string",
  "processing_time_seconds": 3.45
}

Response: 400 Bad Request - Invalid file format
Response: 401 Unauthorized - Not logged in
Response: 500 Internal Server Error - Processing failed
```

### Dashboard & History Routes

#### Get Dashboard
```http
GET /dashboard

Response: 200 OK - User's analysis dashboard (requires authentication)
```

#### Download Report
```http
GET /download_report/<result_id>

Response: 200 OK - PDF file
Response: 404 Not Found - Report doesn't exist
Response: 401 Unauthorized - Not owner of report
```

### Information Routes

#### Home Page
```http
GET /

Response: 200 OK - Landing page (public)
```

#### About Project
```http
GET /about

Response: 200 OK - Project information page (public)
```

#### Model Accuracy
```http
GET /accuracy

Response: 200 OK - Performance metrics page (public)
```

---

## 🧠 Model Architecture

### Hybrid CNN+LSTM Network

```
INPUT AUDIO (MP3/WAV/OGG/FLAC)
    ↓
PREPROCESSING:
  - Load at 16kHz sample rate
  - Normalize amplitude
  - Extract mel-spectrogram (128 bands)
    ↓
FEATURE ENGINEERING:
  - Pad/truncate to 128×128 matrix
  - Dual input preparation:
    * CNN input: (128, 128, 1) - 4D tensor
    * LSTM input: (128, 128) - 3D tensor
    ↓
PARALLEL PROCESSING:
  
  CNN BRANCH:                    LSTM BRANCH:
    ↓                               ↓
  Conv2D(32, 3×3)               LSTM(64 units)
  ReLU activation               ReLU activation
  MaxPooling(2×2)               Dropout(0.5)
  Conv2D(64, 3×3)                 ↓
  ReLU activation               LSTM(32 units)
  Flatten                       ReLU activation
    ↓                             ↓
  Dense(128)                    Dense(64)
  
    ↓ (Concatenate)             ↓
    └────────────┬───────────────┘
                 ↓
            Dense(64, ReLU)
            Dropout(0.5)
                 ↓
         Dense(1, Sigmoid)
                 ↓
        OUTPUT: Probability (0-1)
                 ↓
    POST-PROCESSING:
      - Convert to percentage (0-100%)
      - Threshold 50% for REAL/DEEPFAKE
      - Calculate forensic metrics
      - Generate visualizations
```

### Feature Extraction Process

**Mel-Spectrogram**: Converts audio to frequency domain
- **Frequency Bands**: 128 mel-scaled frequency bins
- **Time Windows**: 128 time frames
- **Normalization**: Standard scaling (mean=0, std=1)

**Forensic Metrics**:
1. **Pitch Variation**: Standard deviation of detected pitch across frames
   - Low variation (< 15%) → AI likely
   - High variation → Human likely

2. **Energy Variation**: Standard deviation of audio energy
   - Low variation (< 0.02) → AI likely (consistent output)
   - High variation → Human likely (natural dynamics)

3. **Spectral Flatness**: Wiener entropy of frequency distribution
   - Low flatness (< 0.15) → AI likely (narrow frequency band)
   - High flatness → Human likely (broad frequency range)

---

## 📊 Model Performance

### Overall Metrics
| Metric | Value |
|--------|-------|
| **Accuracy** | 91.67% |
| **Precision** | 87.5% |
| **Recall** | 100.0% ⭐ |
| **F1-Score** | 0.933 |
| **Loss** | 0.3849 |

### Confusion Matrix
```
                 Predicted
              REAL    DEEPFAKE
Actual  REAL  [4]      [1]        (1 false positive)
        DEEPFAKE [0]   [7]        (0 false negatives)
```

### Key Performance Insights
- ✅ **Zero False Negatives**: All actual deepfakes are caught
- ✅ **High Recall**: Excellent at identifying synthetic audio
- ⚠️ **1 False Positive**: Legitimate audio flagged as fake (acceptable for security)
- 📊 **Model Generalization**: Hybrid architecture outperforms individual models

### Model Comparisons
| Architecture | Accuracy |
|--------------|----------|
| CNN Only | 83.33% |
| LSTM Only | 91.67% |
| **Hybrid (CNN+LSTM)** | **91.67%** |

---

## 🗄️ Database Schema

### Users Table
```sql
CREATE TABLE users (
  user_id INT AUTO_INCREMENT PRIMARY KEY,
  username VARCHAR(100) UNIQUE NOT NULL,
  email VARCHAR(255) UNIQUE NOT NULL,
  password VARCHAR(255) NOT NULL,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

### Audio Files Table
```sql
CREATE TABLE audio_files (
  audio_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  file_name VARCHAR(500) NOT NULL,
  original_name VARCHAR(500),
  uploaded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id)
);
```

### Results Table
```sql
CREATE TABLE results (
  result_id INT AUTO_INCREMENT PRIMARY KEY,
  user_id INT NOT NULL,
  audio_id INT NOT NULL,
  prediction VARCHAR(20),          -- 'REAL' or 'DEEPFAKE'
  confidence DECIMAL(5, 2),        -- 0-100%
  fake_reason VARCHAR(50),         -- AI_CLONED, HUMAN_IMITATION, AUTHENTIC
  pitch_variation DECIMAL(10, 2),
  energy_variation DECIMAL(10, 4),
  spectral_flatness DECIMAL(10, 4),
  processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (user_id) REFERENCES users(user_id),
  FOREIGN KEY (audio_id) REFERENCES audio_files(audio_id)
);
```

---

## ⚙️ Configuration

### Environment Variables (Recommended for Production)

Create a `.env` file in the root directory:
```env
# Database Configuration
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=your_secure_password
DB_NAME=audioshield_db

# Flask Configuration
FLASK_ENV=production
SECRET_KEY=your_random_secret_key
DEBUG=False

# File Upload
MAX_FILE_SIZE=50MB
UPLOAD_FOLDER=uploads/
PLOT_FOLDER=static/plots/
REPORT_FOLDER=reports/

# Model Configuration
MODEL_PATH=deepfake_model.h5
AUDIO_SAMPLE_RATE=16000
MEL_BANDS=128
MAX_SEQUENCE_LENGTH=128
CONFIDENCE_THRESHOLD=50
```

### Flask Application Settings
```python
# app.py
app.config['SECRET_KEY'] = 'audioshield_secret_2026'
app.config['UPLOAD_FOLDER'] = 'uploads/'
app.config['MAX_CONTENT_LENGTH'] = 50 * 1024 * 1024  # 50MB max
ALLOWED_EXTENSIONS = {'mp3', 'wav', 'ogg', 'flac'}
```

---

## 🔒 Security

### Implemented Security Measures

✅ **Password Security**
- Werkzeug password hashing with salts
- SHA-256 based hashing function
- Passwords never stored in plaintext

✅ **Session Management**
- Flask session-based authentication
- Secure cookie with secret key
- Session timeout capabilities

✅ **File Upload Security**
- Whitelist of allowed audio formats
- UUID-based file naming (prevents directory traversal)
- File size validation
- Original filename preserved separately

✅ **Route Protection**
- Login required for sensitive operations
- User ID verification on each request
- Protected API endpoints

✅ **Database Security**
- Parameterized queries (prepared statements)
- Foreign key constraints
- User data isolation

### Security Recommendations for Production

⚠️ **Critical**:
- [ ] Move database credentials to environment variables
- [ ] Use HTTPS/SSL certificates
- [ ] Implement CSRF protection with Flask-WTF
- [ ] Add rate limiting for login attempts
- [ ] Implement logging and monitoring
- [ ] Regular security audits

⚠️ **Important**:
- [ ] Add email verification for new registrations
- [ ] Implement password reset functionality
- [ ] Add 2FA (Two-Factor Authentication)
- [ ] Sanitize user inputs (XSS prevention)
- [ ] Implement input validation
- [ ] Add request timeout configurations

---

## 📖 Usage Guide

### For Regular Users

#### 1. Create an Account
- Click "Register" on the home page
- Enter email, username, and password
- Password must be secure (recommended: 8+ characters, mixed case, numbers)
- Submit and login

#### 2. Upload Audio for Analysis
- Go to "Upload Audio" from dashboard
- Drag and drop audio file or click to select
- Supported formats: MP3, WAV, OGG, FLAC
- Maximum file size: 50MB
- Click "Analyze"

#### 3. Interpret Results
- **Verdict**: REAL or DEEPFAKE
- **Confidence**: 0-100% (higher = more confident)
- **Fake Reason** (if deepfake):
  - AI_CLONED: Computationally generated voice
  - HUMAN_IMITATION: Skilled human imitation
- **Forensic Metrics**: Technical details for experts

#### 4. Download Report
- Click "Download PDF Report" for detailed analysis
- Includes waveform, spectrogram, and metrics
- Professional forensic certificate format

#### 5. View History
- Dashboard shows all previous analyses
- Sort by date, verdict, or confidence
- Compare multiple results

### For System Administrators

#### Start the Application
```bash
# Production start (no debug mode)
python app.py

# Development with auto-reload
export FLASK_ENV=development
export FLASK_DEBUG=1
python app.py
```

#### Monitor Performance
```bash
# Check server logs
tail -f flask_app.log

# Monitor database
mysql -u root -p -e "SELECT * FROM results LIMIT 10;"
```

#### Backup Database
```bash
# Full backup
mysqldump -u root -p audioshield_db > backup_$(date +%Y%m%d_%H%M%S).sql

# User data only
mysqldump -u root -p audioshield_db users results > users_backup.sql
```

#### Maintain Storage
```bash
# Clean old uploaded files (>30 days)
find uploads/ -type f -mtime +30 -delete

# Archive old reports
tar -czf reports_archive_$(date +%Y%m).tar.gz reports/
```

---

## 🐛 Troubleshooting

### Common Issues

#### 1. MySQL Connection Error
**Error**: `Can't connect to MySQL server on 'localhost'`

**Solutions**:
```bash
# Check MySQL service
mysql -u root -p -e "SELECT 1;"

# Verify credentials in app.py
# Make sure MySQL is running
# Windows: net start MySQL80
# Linux: sudo systemctl start mysql
```

#### 2. Model Loading Error
**Error**: `Failed to load deepfake_model.h5`

**Solutions**:
```bash
# Verify file exists
ls -la deepfake_model.h5

# Reinstall TensorFlow
pip install --upgrade tensorflow

# Check file integrity
file deepfake_model.h5
```

#### 3. Audio Processing Error
**Error**: `librosa.load() failed`

**Solutions**:
```bash
# Reinstall librosa and dependencies
pip install --upgrade librosa scipy numpy

# Verify audio file format
file uploaded_audio.mp3

# Check file size limits
```

#### 4. Session/Login Issues
**Error**: `User not authenticated`

**Solutions**:
```bash
# Clear browser cookies
# Hard refresh (Ctrl+Shift+R)
# Try incognito/private mode
# Check Flask SECRET_KEY is set
```

#### 5. Out of Memory During Processing
**Error**: `MemoryError: Unable to allocate ...`

**Solutions**:
```python
# In ai_engine.py, reduce batch processing
# Limit concurrent uploads
# Increase system RAM or add swap
```

#### 6. PDF Generation Fails
**Error**: `ReportLab error during PDF creation`

**Solutions**:
```bash
# Verify ReportLab installation
pip install --upgrade reportlab

# Check disk space for reports/
df -h

# Verify matplotlib cache
rm -rf ~/.matplotlib
```

### Debug Mode

Enable detailed debugging:
```python
# In app.py
app.debug = True
app.logger.setLevel(logging.DEBUG)

# Check logs
tail -f flask_app.log
```

---

## 🤝 Contributing

Contributions are welcome! We appreciate your help in improving AudioShield.

### Development Setup
```bash
# Clone repo
git clone https://github.com/yourusername/audio_shield.git
cd audio_shield

# Create feature branch
git checkout -b feature/your-feature-name

# Make changes and test
python -m pytest tests/

# Commit with clear messages
git commit -m "Add: Description of your feature"

# Push and create pull request
git push origin feature/your-feature-name
```

### Code Standards
- Follow PEP 8 for Python code
- Use meaningful variable names
- Add docstrings to functions
- Test all new features
- Update README for new features

### Areas for Contribution
- [ ] Model improvements and retraining
- [ ] Additional audio format support
- [ ] Mobile app frontend
- [ ] Database optimization
- [ ] API documentation
- [ ] UI/UX enhancements
- [ ] Security hardening
- [ ] Performance optimization

---

## 📝 License

This project is licensed under the **MIT License** - see the [LICENSE](LICENSE) file for details.

### MIT License Summary
- ✅ You can use this for commercial purposes
- ✅ You can modify and distribute
- ✅ You must include license notice
- ❌ No warranty provided

---

## 👥 Authors & Acknowledgments

**AudioShield Development Team**

### Special Thanks
- TensorFlow & Keras teams for deep learning framework
- librosa for audio processing capabilities
- Flask team for excellent web framework
- MySQL for robust database solution

---

## 📧 Support & Contact

For issues, questions, or suggestions:

- **Email**: support@audio-shield.io
- **GitHub Issues**: [Report a bug](https://github.com/yourusername/audio_shield/issues)
- **Documentation**: [Full Docs](docs/README.md)
- **Website**: [www.audio-shield.io](https://www.audio-shield.io)

---

## 🔄 Changelog

### Version 1.0.0 (Current)
- ✅ User authentication system
- ✅ Audio upload and processing
- ✅ Deepfake detection with 91.67% accuracy
- ✅ Dashboard and analysis history
- ✅ PDF report generation
- ✅ Responsive UI with cyber theme
- ✅ Model performance metrics

---

## 🎓 Technical Documentation

For detailed technical information:
- [Model Training Guide](docs/MODEL_TRAINING.md)
- [API Reference](docs/API_REFERENCE.md)
- [Database Guide](docs/DATABASE.md)
- [Deployment Guide](docs/DEPLOYMENT.md)

---

**AudioShield v1.0.0** | Built with ❤️ for audio security

*Last Updated: April 2026*
