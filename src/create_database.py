from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import create_engine, MetaData
import json
import sys

# Create a SQLite database file or connect to an existing one
engine = create_engine('sqlite:///databases/chef_lock.db', echo=True)  # Replace with your database file name
Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

class RestaurantInfo(Base):
    __tablename__ = 'restaurant_info'

    id = Column(Integer, primary_key=True)
    owner = Column(String)
    restaurant = Column(String)
    address = Column(String)
    genre = Column(Text)
    meal_voucher_code = Column(String)
    meal_voucher_description = Column(String)

class MenuItem(Base):
    __tablename__ = 'menu_items'

    id = Column(Integer, primary_key=True)
    restaurant_id = Column(Integer, ForeignKey('restaurant_info.id'))
    item_name = Column(String)
    category = Column(String)
    description = Column(String)
    price = Column(Float)
    currency = Column(String)
    restaurant = relationship('RestaurantInfo', backref='menu_items')

def populate(file_path):
    Base.metadata.create_all(engine)

    with open(file_path, 'r') as file:
        jsondata = json.load(file)

    restaurant_data = jsondata.get('restaurantInfo')

    restaurant_info = RestaurantInfo(
        owner=restaurant_data['owner'],
        restaurant=restaurant_data['restaurant'],
        address=restaurant_data['address'],
        genre=json.dumps(restaurant_data['genre']),
        meal_voucher_code=restaurant_data['mealVoucher']['code'],
        meal_voucher_description=restaurant_data['mealVoucher']['description']
    )

    session.add(restaurant_info)
    session.commit()

    menu_data = jsondata.get('restaurantInfo', {}).get('menu', [])

    for item_data in menu_data:
        menu_item = MenuItem(
            restaurant=restaurant_info,
            item_name=item_data['itemName'],
            category=item_data['category'],
            description=item_data['description'],
            price=item_data['price'],
            currency=item_data['currency']
        )
        session.add(menu_item)

    session.commit()

def main():
    if len(sys.argv) < 2:
        print("Usage: python create_database.py json_file")
        sys.exit(1)

    json_file = sys.argv[1]
    populate(json_file)

if __name__ == "__main__":
    main()
