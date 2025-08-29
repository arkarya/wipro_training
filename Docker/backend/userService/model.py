from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

class Users(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.String(10), primary_key=True)
    name = db.Column(db.String(30), nullable=False)
    username = db.Column(db.String(30), nullable = False)
    date_of_birth = db.Column(db.Date)
    email = db.Column(db.String(40))
    phone_number = db.Column(db.String(10), nullable=False)
    password = db.Column(db.String(30), nullable = False)
    

    def to_dict(self):
        return {
            'id': self.id,
            'name' : self.name,
            'username' : self.username,
            'date_of_birth' : self.date_of_birth.isoformat(),
            'email' : self.email,
            'phone_number' : self.phone_number,
            'password' : self.password
        }
