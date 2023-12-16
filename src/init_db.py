import json
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float, Text, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import create_engine, MetaData
from sqlalchemy.ext.declarative import declarative_base

from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship

Base = declarative_base()

class User(Base):
    __tablename__ = 'users_info'

    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)
    public_key = Column(String)
    documents = relationship('Document', backref='user')  # One-to-many relationship with Document

class Document(Base):
    __tablename__ = 'documents_info'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users_info.id'))  # Foreign key referencing the users_info table
    restaurant_name = Column(String)
    protected_document = Column(Text)
    restaurant_public_key = Column(String)
    review_star = Column(Integer, nullable=True)
    review_text = Column(String, nullable=True)

db_username = 'postgres'
db_password = '123'
db_host = 'localhost'
db_name = 'postgres'

# Construct the PostgreSQL connection string
postgres_url = f'postgresql+psycopg2://{db_username}:{db_password}@{db_host}/{db_name}'
engine = create_engine(postgres_url, echo=True)
Base.metadata.create_all(engine)

Session = sessionmaker(bind=engine)
dbsession = Session()

if __name__ == "__main__":
    # Create tables

    def populate(session):
        user1 = User(
            username='User1',
            password='123',
            public_key='keys/users/user1/public_key.pem',
        )
        session.add(user1)

        with open('intro/outputs/document1_user1_protected.json', 'r') as file:
            document1json = json.load(file)

        document1 = Document(
            restaurant_name="Smith's Bistro",
            protected_document=json.dumps(document1json),
            restaurant_public_key='keys/restaurants/restaurant1/public_key.pem',  # Corrected restaurant's public key
            user=user1
        )
        session.add(document1)

        with open('intro/outputs/document2_user1_protected.json', 'r') as file:
            document2json = json.load(file)

        document2 = Document(
            restaurant_name="El Pueblo",
            protected_document=json.dumps(document2json),
            restaurant_public_key='keys/restaurants/restaurant2/public_key.pem',  # Corrected restaurant's public key
            user=user1
        )
        session.add(document2)

        session.commit()

    # Populate the database
    populate(dbsession)