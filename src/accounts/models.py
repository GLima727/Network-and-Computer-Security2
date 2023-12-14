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

