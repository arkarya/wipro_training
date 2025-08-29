from flask import Flask, render_template, request

app = Flask(__name__)

employees = [
    {"id":1, "name":'Sunil', "dept":'HR'},
    {"id":2, "name":'Anil', "dept":'Dev'},
    {"id":3, "name":'Praveen', "dept":'Finance'},
    {"id":4, "name":'Kiran', "dept":'Excecutive'},
    {"id":5, "name":'Suresh', "dept":'Testing'},
    {"id":6, "name":'Jinja', "dept":'Operations'},
]

@app.route('/')
def home():
    return render_template('display.html', employees=employees)

@app.route('/save', methods=['POST'])
def save():
    data = request.get_json()
    employees.append(data)
    return render_template('display.html', employees=employees)

if __name__=='__main__':
    app.run(debug=True)