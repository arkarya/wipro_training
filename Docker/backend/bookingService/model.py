from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Bookings(db.Model):
    __tablename__ = 'bookings'
    id = db.Column(db.String(10), primary_key=True)
    user_id = db.Column(db.String(10), nullable = False)
    total_adults = db.Column(db.Integer, nullable = False)
    total_children = db.Column(db.Integer, default=0)
    amt_paid = db.Column(db.Integer, nullable = False)
    date = db.Column(db.Date, nullable = False)
    pkg_id = db.Column(db.String(10), nullable = False)

    def to_dict(self):
        return {
            'id': self.id,
            'user_id' : self.user_id,
            'total_adults': self.total_adults,
            'total_children': self.total_children,
            'amt_paid': self.amt_paid,
            'date' : self.date.isoformat(),
            'pkg_id': self.pkg_id
        }
