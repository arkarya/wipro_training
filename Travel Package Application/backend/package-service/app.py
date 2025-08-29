from flask import Flask, request
from flask_cors import CORS
from flask_restful import Resource, Api
from model import db, Packages
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
CORS(app)
app.url_map.strict_slashes = False
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)
api = Api(app)

class Package(Resource):
    def get(self):
        packages = Packages.query.all()
        return ([package.to_dict() for package in packages]), 200

    def post(self):
        package = request.get_json()
        new_package = Packages(
            name = package['name'],
            type = package['type'],
            destination = package['destination'],
            country = package['country'],
            price = package['price'],
            duration_days = package['duration_days'],
            start_date = package['start_date'],
            description = package['description'],
            total_slots = package['total_slots'],
            available_slots = package['available_slots'],
            imager_url1 = package['image_url1'],
            imager_url2 = package['image_url2'],
            imager_url3 = package['image_url3']
        )
        db.session.add(new_package)
        db.session.commit()
        return {'message' : 'Package added successfully'}, 201

class PackageDetails(Resource):
    def get(self,id):
        package = Packages.query.filter_by(id = id).first()
        if not package:
            return {'message' : 'Package Not Found'}, 404
        
        return package.to_dict(), 200
    
    def put(self, id):
        data = request.get_json()
        package = Packages.query.filter_by(id = id).first()
        if not package:
            return {'message' : "Package Doesn't exist"}, 404
        
        for field in ['name', 'type', 'destination', 'country','price', 'duration_days', 'start_date', 'description', 
                      'total_slots', 'available_slots', 'imager_url1', 'imager_url2', 'imager_url3' ]:
            if field in data:
                setattr(package, field, data[field])

        db.session.commit()
        return {'message' : 'Package Updated'}, 200
            
    def delete(self, id):
        package = Packages.query.filter_by(id = id).first()
        if not package:
            return {'message' : "Package Doesn't exist"}, 404
        
        db.session.delete(package)
        db.session.commit()
        return {'message' : 'Package removed'}, 200

class PackageType(Resource):
    def get(self,package_type):
        packages = Packages.query.filter_by(type = package_type).all()
        if not packages:
            return {'meassage' : 'No such package type available'}, 404
        
        return ([package.to_dict() for package in packages]), 200
    
class PackageDestination(Resource):
    def get(self,destination):
        packages = Packages.query.filter_by(destination = destination).all()
        if not packages:
            return {'meassage' : 'No package for this destinaion'}, 404
        
        return ([package.to_dict() for package in packages]), 200
    
class PackageCountry(Resource):
    def get(self,country):
        packages = Packages.query.filter_by(country = country).all()
        if not packages:
            return {'meassage' : 'No package for this country'}, 404
        
        return ([package.to_dict() for package in packages]), 200

api.add_resource(Package, '/packages')
api.add_resource(PackageDetails, '/packages/<id>')
api.add_resource(PackageType, '/packages/type=<package_type>')
api.add_resource(PackageDestination, '/packages/destination=<destination>')
api.add_resource(PackageCountry, '/packages/country=<country>')
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    CORS(app, resources={r"/*": {"origins": "http://frontend:80"}})
    app.run(host='0.0.0.0',port=5002,debug=True)