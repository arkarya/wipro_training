from flask import Flask, render_template

app=Flask(__name__)

@app.route('/')
def home():
    return '<h2 style="text-align:center;"> Welcome Home</h2>'

@app.route('/login')
def login():
    return 'Login component is called.'

@app.route('/welcome/<name>/<place>')
def greet(name,place):
    return render_template('welcome.html',name=name, place=place)

if __name__ == '__main__':
    app.run(debug=True)