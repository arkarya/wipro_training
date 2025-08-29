from sqlalchemy import Column, String, Integer, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
Base = declarative_base()

class Booking(Base):
    __tablename__ = 'bookings'
    bkg_id = Column(String(7), primary_key=True)
    name = Column(String(30))
    email = Column(String(36))
    total_adults = Column(Integer())
    total_childs = Column(Integer())
    amt_paid = Column(Integer())
    pkg_id = Column(String(7))

engine = create_engine("mysql+pymysql://root:Password%401@localhost/travel_pkg", echo=True)

Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
session = Session()

bkg1 = Booking(bkg_id = 'BKG1001', name = 'Praveen', email = 'praveeen@gmail.com', total_adults = 2, total_childs = 1, amt_paid = 45000, pkg_id = 'PKG1001')
bkg2 = Booking(bkg_id = 'BKG1002', name = 'Satish', email = 'satish@gmail.com', total_adults = 2, total_childs = 1, amt_paid = 48000, pkg_id = 'PKG1002')
bkg3 = Booking(bkg_id = 'BKG1003', name = 'Binu', email = 'binu@gmail.com', total_adults = 2, total_childs = 2, amt_paid = 44000, pkg_id = 'PKG1003')
bkg4 = Booking(bkg_id = 'BKG1004', name = 'Lakshmi', email = 'lakshmi@gmail.com', total_adults = 2, total_childs = 2, amt_paid = 51000, pkg_id = 'PKG1002')
bkg5 = Booking(bkg_id = 'BKG1005', name = 'Subaiah', email = 'subaiah@gmail.com', total_adults = 2, total_childs = 1, amt_paid = 42000, pkg_id = 'PKG1001')

session.add_all([bkg1, bkg2, bkg3, bkg4, bkg5])
session.commit()

bookings = session.query(Booking).all()

for booking in bookings:
    print(f"{booking.bkg_id} - {booking.name} - {booking.email} - {booking.amt_paid} - {booking.pkg_id}")