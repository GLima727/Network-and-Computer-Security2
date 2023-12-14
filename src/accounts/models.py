import json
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
    document_name = Column(String)
    protected_document = Column(Text)
    public_key = Column(String)
    review = Column(Integer, nullable=True)

# Helper function to populate the database with initial data
def populate(session):
    user1 = User(
        username='User1',
        password='123',
        public_key='/keys/users/user1/public_key.pem',
    )
    session.add(user1)

    with open('../intro/outputs/document1_user1_protected.json', 'r') as file:
        document1json = json.load(file)

    document1 = Document(
        document_name='Document 1',
        protected_document=json.dumps(document1json),
        user=user1
    )
    session.add(document1)

    with open('../intro/outputs/document2_user1_protected.json', 'r') as file:
        document2json = json.load(file)

    document2 = Document(
        document_name='Document 2',
        protected_document=json.dumps(document2json),
        public_key='/keys/users/user1/public_key.pem',
        user=user1
    )
    session.add(document2)

    session.commit()

if __name__ == "__main__":
    from sqlalchemy import create_engine
    from sqlalchemy.orm import sessionmaker

    db_username = 'postgres'
    db_password = '123'
    db_host = 'localhost'
    db_name = 'postgres'

    # Construct the PostgreSQL connection string
    postgres_url = f'postgresql+psycopg2://{db_username}:{db_password}@{db_host}/{db_name}'
    engine = create_engine(postgres_url, echo=True)

    Base.metadata.create_all(engine)

    Session = sessionmaker(bind=engine)
    session = Session()

    # Populate the database
    populate(session)
