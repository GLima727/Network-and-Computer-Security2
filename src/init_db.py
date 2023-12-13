import json
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float, Text, Table
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy import create_engine, MetaData

db_username = 'postgres'
db_password = '123'
db_host = 'localhost'
db_name = 'postgres'

# Construct the PostgreSQL connection string
postgres_url = f'postgresql+psycopg2://{db_username}:{db_password}@{db_host}/{db_name}'
engine = create_engine(postgres_url, echo=True)

Base = declarative_base()
Session = sessionmaker(bind=engine)
session = Session()

metadata = MetaData()
metadata.reflect(bind=engine)
metadata.drop_all(engine)


class User(Base):
    __tablename__ = 'users_info'

    id = Column(Integer, primary_key=True)
    username = Column(String)
    password = Column(String)
    private_key = Column(String)
    documents = relationship('Document', backref='user')  # One-to-many relationship with Document

class Document(Base):
    __tablename__ = 'documents_info'

    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users_info.id'))  # Foreign key referencing the users_info table
    document_name = Column(String)
    protected_document = Column(Text)
    public_key = Column(String)
    review = Column(Text, nullable=True)

Base.metadata.create_all(engine)

def populate():
    # Create the first user (JohnDoe) and associate documents with this user
    john_doe = User(
        username='JohnDoe',
        password='securepassword',
        private_key='supersecretkey',
    )
    session.add(john_doe)

    with open('intro/inputs/document1.json', 'r') as file:
        document1json = json.load(file)

    document1 = Document(
        document_name='Document 1',
        protected_document= json.dumps(document1json),
        public_key='some_key',
        user=john_doe
    )
    session.add(document1)

    document2 = Document(
        document_name='Document 2',
        protected_document='Some other text',
        public_key='another_key',
        user=john_doe
    )
    session.add(document2)

    # Commit changes for the first user
    session.commit()

    # Create a new user (JaneDoe) and associate existing documents with this user
    jane_doe = User(
        username='JaneDoe',
        password='anotherpassword',
        private_key='anothersecretkey',
    )
    session.add(jane_doe)

    # Get the existing documents and associate them with the new user
    john_documents = session.query(Document).filter_by(user=john_doe).all()

    for doc in john_documents:
        new_doc = Document(
            document_name=doc.document_name,
            protected_document='Different text for JaneDoe',
            public_key=doc.public_key,
            user=jane_doe
        )
        session.add(new_doc)

    # Commit changes for the second user
    session.commit()

if __name__ == "__main__":
    populate()