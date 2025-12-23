from flask import Flask, render_template
from datetime import datetime

app = Flask(__name__)

@app.route('/')
def index():
    # Birthday date: January 23, 2026
    birthday = datetime(2026, 1, 23, 0, 0, 0)
    return render_template('index.html', birthday=birthday.strftime('%Y-%m-%d %H:%M:%S'))

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
