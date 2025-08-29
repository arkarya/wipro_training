from flask import Flask, request
from flask_restful import Resource, Api
from flask_cors import CORS, cross_origin
import requests
from model import db, Bookings
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
app.url_map.strict_slashes = False
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)
api = Api(app)

GATEWAY_URL = 'http://gateway:5000/api'

class Book(Resource):
    def post(self):
        booking = request.get_json()
        pkg_details = requests.get(f"{GATEWAY_URL}/package/{booking['pkg_id']}")
        
        if pkg_details.status_code == 404:
            return {'message' : "Package doesn't exists."}, 404
        
        pkg_details = pkg_details.json()
        available_seats = pkg_details['available_seats']
        new_availability = available_seats - booking['total_adults'] - booking['total_children']
        if new_availability < 0:
            return {'message' : f'Only {available_seats} are available'}, 409
        
        new_booking = Bookings(
            id = booking['id'],
            user_id = booking['user_id'],
            total_adults = booking['total_adults'],
            total_children = booking['total_children'],
            amt_paid = booking['amt_paid'],
            date = booking['date'],
            pkg_id = booking['pkg_id']
        )

        update_availability = requests.put(f"{GATEWAY_URL}/package/{pkg_details['id']}", json = {'available_seats' : new_availability})
        if update_availability.status_code != 200:
            return {'message' : 'Booking Unsuccessful'},500
        
        db.session.add(new_booking)
        db.session.commit()
        return {'message' : 'Booking Confirmed'}, 201

class BookingDetails(Resource):
    def get(self,id):
        booking = Bookings.query.get(id)
        if not booking:
            return {'message' : 'Booking Not Found'}, 404
        return booking.to_dict(), 200
    
    def put(self, id):
        data = request.get_json()
        booking = Bookings.query.get(id)
        if not booking:
            return {'message' : "Booking Doesn't exist"}, 404
        
        for field in ['user_id', 'total_adults', 'total_children', 'amt_paid', 'date', 'pkg_id']:
            if field in data:
                setattr(booking, field, data[field])

        db.session.commit()
        return {'message' : 'Booking Updated'}, 200
            
    def delete(self, id):
        booking = Bookings.query.get(id)
        if not booking:
            return {'message' : "Booking Doesn't exist"}, 404
        
        db.session.delete(booking)
        db.session.commit()
        return {'message' : 'Booking Canceled'}, 200


class BookingHistory(Resource):
    def get(self,id):
        booking_history = Bookings.query.filter_by(user_id = id).all()
        if not booking_history:
            return {'message' : 'No bookings yet'}, 404
        
        return ([booking.to_dict() for booking in booking_history]), 200

api.add_resource(Book, '/booking')
api.add_resource(BookingDetails, '/booking/<id>')
api.add_resource(BookingHistory, '/booking/users/<id>')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    CORS(app, resources={r"/*": {"origins": "http://host.docker.internal:4200"}})  
    app.run(host='0.0.0.0',port=5002,debug=True)
    