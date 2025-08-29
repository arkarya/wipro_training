from flask import Flask, request, render_template

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/login', methods=['GET', 'POST'])
def login_page():
    return render_template('login.html')

@app.route('/get', methods=['GET'])
def get():
    return 'GET method is called.'

@app.route('/post', methods=['POST'])
def post():
    return 'POST method is called.'

@app.route('/put', methods=['PUT'])
def put():
    return 'PUT method is called.'

@app.route('/delete', methods=['DELETE'])
def delete():
    return 'DELETE method is called.'

@app.route('/options', methods=['OPTIONS'])
def options():
    return 'OPTIONS method is called.'

if __name__ == '__main__':
    app.run(debug=True)