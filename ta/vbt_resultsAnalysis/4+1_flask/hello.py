from flask import Flask
app = Flask(__name__)


@app.route('/index2')
def hello_world():
    return 'hello.py'

@app.route('/')
def index():
    return "index_hello"

@app.route('/index')
def index2():
    return "index2_hello"

@app.route('/<window_name>')
def get_asfd_from_window_name(window_name):
    return window_name + "asdf"


app.run()