# 💖 Birthday Countdown for Firza Iqbal

A beautiful love-themed birthday countdown web application built with Python Flask. Counts down to January 23, 2026 with days, hours, minutes, and seconds.

## ✨ Features

- Real-time countdown timer
- Beautiful love-themed design with gradient backgrounds
- Animated floating hearts
- Responsive design for mobile and desktop
- Easy to deploy

## 🚀 Quick Start

### Local Development

1. **Install Python** (version 3.7 or higher)

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your browser:**
   Navigate to `http://localhost:5000`

## 📦 Deployment Options

### Option 1: Deploy to Heroku

1. **Install Heroku CLI** and login:
   ```bash
   heroku login
   ```

2. **Create a Procfile** in the project root:
   ```bash
   echo "web: gunicorn app:app" > Procfile
   ```

3. **Initialize git and deploy:**
   ```bash
   git init
   git add .
   git commit -m "Initial commit"
   heroku create your-app-name
   git push heroku main
   ```

### Option 2: Deploy to PythonAnywhere

1. Upload all files to PythonAnywhere
2. Create a new web app with Flask
3. Set the source code directory
4. Configure WSGI file to point to your app
5. Reload the web app

### Option 3: Deploy to Render

1. Create account at render.com
2. Create new "Web Service"
3. Connect your GitHub repository
4. Build command: `pip install -r requirements.txt`
5. Start command: `gunicorn app:app`

### Option 4: Deploy to Railway

1. Create account at railway.app
2. Create new project from GitHub
3. Railway will auto-detect Flask app
4. Deploy automatically

## 📁 Project Structure

```
count_down/
│
├── app.py              # Flask application
├── requirements.txt    # Python dependencies
├── templates/
│   └── index.html     # Main HTML template
└── static/
    └── style.css      # CSS styling
```

## 🎨 Customization

To change the birthday date, edit `app.py`:

```python
birthday = datetime(2026, 1, 23, 0, 0, 0)
```

To customize colors and theme, edit `static/style.css`.

## 🔧 Requirements

- Python 3.7+
- Flask 3.0.0
- gunicorn 21.2.0 (for deployment)

## 💕 Made with Love

Created for Firza Iqbal's birthday celebration! 🎂
