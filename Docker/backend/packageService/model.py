from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Packages(db.Model):
    __tablename__ = 'packages'
    id = db.Column(db.String(10), primary_key=True)
    name = db.Column(db.String(30), nullable = False)
    type = db.Column(db.String(20), nullable = False)
    destination = db.Column(db.String(20), nullable = False)
    country = db.Column(db.String(20), nullable = False)
    no_of_days = db.Column(db.Integer, nullable = False)
    price = db.Column(db.Integer, nullable = False)
    total_seats = db.Column(db.Integer, nullable = False)
    available_seats = db.Column(db.Integer, nullable = False)
    start_date = db.Column(db.Date, nullable = False)

    def to_dict(self):
        return {
            'id': self.id,
            'name' : self.name,
            'type' : self.type,
            'destination' : self.destination,
            'country' : self.country,
            'no_of_days' : self.no_of_days,
            'total_seats' : self.total_seats,
            'available_seats' : self.available_seats,
            'price': self.price,
            'start_date' : self.start_date.isoformat()
        }
