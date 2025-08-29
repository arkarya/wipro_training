from flask import Flask, request
from flask_restful import Resource, Api
from model import db, Packages
from config import SQLALCHEMY_DATABASE_URI, SQLALCHEMY_TRACK_MODIFICATIONS

app = Flask(__name__)
app.url_map.strict_slashes = False
app.config['SQLALCHEMY_DATABASE_URI'] = SQLALCHEMY_DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = SQLALCHEMY_TRACK_MODIFICATIONS
db.init_app(app)
api = Api(app)

class Package(Resource):
    def get(self):
        pkgs = Packages.query.all()
        return ([pkg.to_dict() for pkg in pkgs]), 200

    def post(self):
        package = request.get_json()
        new_package = Packages(
            id = package['id'],
            name = package['name'],
            type = package['type'],
            destination = package['destination'],
            country = package['country'],
            no_of_days = package['no_of_days'],
            price = package['price'],
            total_seats = package['total_seats'],
            available_seats = package['available_seats'],
            start_date = package['start_date']
        )
        db.session.add(new_package)
        db.session.commit()
        return {'message' : 'Package added successfully'}, 201

class PackageDetails(Resource):
    def get(self,id):
        package = Packages.query.get(id)
        if not package:
            return {'message' : 'Package Not Found'}, 404
        
        return package.to_dict(), 200
    
    def put(self, id):
        data = request.get_json()
        package = Packages.query.get(id)
        if not package:
            return {'message' : "Package Doesn't exist"}, 404
        
        for field in ['name', 'type', 'destination', 'country', 'no_of_days', 'price', 'total_seats', 'available_seats', 'start_date']:
            if field in data:
                setattr(package, field, data[field])

        db.session.commit()
        return {'message' : 'Package Updated'}, 200
            
    def delete(self, id):
        package = Packages.query.get(id)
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

api.add_resource(Package, '/package')
api.add_resource(PackageDetails, '/package/<id>')
api.add_resource(PackageType, '/package/type=<package_type>')
api.add_resource(PackageDestination, '/package/destination=<destination>')
api.add_resource(PackageCountry, '/package/country=<country>')
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(host='0.0.0.0',port=5001,debug=True)