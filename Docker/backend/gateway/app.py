from flask import Flask, request, jsonify
import requests

app = Flask(__name__)
app.url_map.strict_slashes = False

PACKAGE_SERVICE_URL = 'http://package:5001/package'
BOOKING_SERVICE_URL = 'http://booking:5002/booking'
USER_SERVICE_URL = 'http://user:5003/users'

@app.route('/api/package', methods=['GET', 'POST'])
def package():
    if request.method == 'POST':
        response = requests.post(f"{PACKAGE_SERVICE_URL}/", json = request.json)
    else:
        response = requests.get(f"{PACKAGE_SERVICE_URL}/")

    return jsonify(response.json()), response.status_code

@app.route('/api/package/<id>', methods=['GET', 'PUT', 'DELETE'])
def package_details(id):
    if request.method == 'PUT':
        response = requests.put(f"{PACKAGE_SERVICE_URL}/{id}", json = request.json)
    elif request.method == 'DELETE':
        response = requests.delete(f"{PACKAGE_SERVICE_URL}/{id}")
    else:
        response = requests.get(f"{PACKAGE_SERVICE_URL}/{id}")
    return jsonify(response.json()), response.status_code

@app.route('/api/package/type=<package_type>')
def package_by_type(package_type):
        response = requests.get(f"{PACKAGE_SERVICE_URL}/type={package_type}")
        return jsonify(response.json()), response.status_code

@app.route('/api/package/destination=<destination>')
def package_by_destination(destination):
        response = requests.get(f"{PACKAGE_SERVICE_URL}/destination={destination}")
        return jsonify(response.json()), response.status_code

@app.route('/api/package/country=<country>')
def package_by_country(country):
        response = requests.get(f"{PACKAGE_SERVICE_URL}/country={country}")
        return jsonify(response.json()), response.status_code

@app.route('/api/booking', methods=['POST'])
def booking():
    if request.method == 'POST':
        response = requests.post(f"{BOOKING_SERVICE_URL}/", json = request.json)

    return jsonify(response.json()), response.status_code

@app.route('/api/booking/<id>', methods=['GET', 'PUT', 'DELETE'])
def booking_details(id):
    if request.method == 'PUT':
        response = requests.put(f"{BOOKING_SERVICE_URL}/{id}", json = request.json)
    elif request.method == 'DELETE':
        response = requests.delete(f"{BOOKING_SERVICE_URL}/{id}")
    else:
        response = requests.get(f"{BOOKING_SERVICE_URL}/{id}")

    return jsonify(response.json()), response.status_code

@app.route('/api/booking/users/<id>')
def booking_history(id):
    response = requests.get(f"{BOOKING_SERVICE_URL}/users/{id}")
    return jsonify(response.json()), response.status_code

@app.route('/api/users', methods=['POST'])
def user():
    if request.method == 'POST':
        response = requests.post(f"{USER_SERVICE_URL}/", json = request.json)

    return jsonify(response.json()), response.status_code

@app.route('/api/users/<id>', methods=['GET', 'PUT', 'DELETE'])
def user_details(id):
    if request.method == 'PUT':
        response = requests.put(f"{USER_SERVICE_URL}/{id}", json = request.json)
    elif request.method == 'DELETE':
        response = requests.delete(f"{USER_SERVICE_URL}/{id}")
    else:
        response = requests.get(f"{USER_SERVICE_URL}/{id}")

    return jsonify(response.json()), response.status_code



if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)