import os
from flask import Flask, render_template

app = Flask(__name__)
app.secret_key = os.environ.get("SESSION_SECRET")

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/usecase')
def usecase():
    return render_template('usecase.html')

@app.route('/activity')
def activity():
    return render_template('activity.html')

@app.route('/classdiagram')
def classdiagram():
    return render_template('classdiagram.html')

@app.route('/sequence')
def sequence():
    return render_template('sequence.html')

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
