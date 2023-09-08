from flask import Flask
app = Flask(__name__)

@app.route('/')
@app.route('/index')
def index():
    return "indexxx"
@app.route('/index2')
def index2():
    return "index2"
app.run()
