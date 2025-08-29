from flask import Flask, render_template, request

app=Flask(__name__)

@app.route('/')
def home():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.args.get('uname')
    password = request.args.get('paswd')
    if username =='admin' and password == 'admin':
        return render_template('success.html')
    else:
        return '<script>alert("Login failed")</script>'
if __name__ == '__main__':
    app.run(debug=True)