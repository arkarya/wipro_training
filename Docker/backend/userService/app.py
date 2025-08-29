from flask import Flask, request
from flask_restful import Resource, Api
from model import db, Users
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
app.url_map.strict_slashes = False
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)
api = Api(app)

class User(Resource):
    def post(self):
        user = request.get_json()
        new_user = Users(
            id = user['id'],
            name = user['name'],
            username = user['username'],
            date_of_birth = user['date_of_birth'],
            email = user['email'],
            phone_number = user['phone_number'],
            password = user['password']
        )
        db.session.add(new_user)
        db.session.commit()
        return {'message' : 'User added successfully'}, 201

class UserDetails(Resource):
    def get(self,id):
        user = Users.query.get(id)
        if not user:
            return {'message' : 'User Not Found'}, 404
        
        return user.to_dict(), 200
    
    def put(self, id):
        data = request.get_json()
        user = Users.query.get(id)
        if not user:
            return {'message' : "User Doesn't exist"}, 404
        
        for field in ['name', 'username', 'date_of_birth', 'email', 'phone_number', 'password']:
            if field in data:
                setattr(user, field, data[field])

        db.session.commit()
        return {'message' : 'User Updated'}, 200
            
    def delete(self, id):
        user = Users.query.get(id)
        if not user:
            return {'message' : "User Doesn't exist"}, 404
        
        db.session.delete(user)
        db.session.commit()
        return {'message' : 'User deleted'}, 200

api.add_resource(User, '/users')
api.add_resource(UserDetails, '/users/<int:id>')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0',port=5003,debug=True)