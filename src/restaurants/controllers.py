import json
from flask import jsonify, request, session

from src.security_library.algos import verify_signature
from ..init_db import Document, User, Base, Session
from sqlalchemy import create_engine, Column, Integer, String, ForeignKey, Float, Text, Table
from sqlalchemy.orm import sessionmaker, relationship
from sqlalchemy.ext.declarative import declarative_base

#Base = declarative_base()



db_session = Session()

def login_controller():
    data = request.get_json()
    if not data or 'usr' not in data or 'pswd' not in data:
        return jsonify({'message': 'Invalid request. Provide usr: username and pswd: password in JSON.'}), 400

    usr = data.get('usr')
    pswd = data.get('pswd')

    user = db_session.query(User).filter_by(username=usr, password=pswd).first()
    
    if user:
        session['logged_in_user'] = user.id
        return jsonify({'message': 'Login successful!'}), 200
    else:
        return jsonify({'message': 'Login failed! Invalid credentials.'}), 401

def documents_controller():

    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        documents = db_session.query(Document).filter_by(user_id=logged_in_user).all()
        document_list = []
        for doc in documents:
            document_info = {
                "Restaurant Name": doc.restaurant_name,
                "Text": doc.protected_document
            }
            document_list.append(document_info)

        return jsonify(document_list), 200
    else:
        return jsonify({"error": "User not logged."}), 404

def review_controller():

    db_username = 'postgres'
    db_password = '123'
    db_host = 'localhost'
    db_name = 'postgres'

    # # Construct the PostgreSQL connection string
    postgres_url = f'postgresql+psycopg2://{db_username}:{db_password}@{db_host}/{db_name}'
    engine = create_engine(postgres_url, echo=True)
    Base.metadata.create_all(engine)
    db_session = Session()

    data = request.get_json()
    if not data or 'restaurant' not in data or 'review' not in data or 'signature' not in data:
        return jsonify({'message': 'Invalid request. Provide restaurant: name and review: value in JSON.'}), 400

    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        obj = {"restaurant" : data.get('restaurant'), "review" : data.get('review')}
        signature = data.get("signature")
        review = data.get('review')
        user_public_key = db_session.query(User).filter_by(id=logged_in_user).first().public_key

        if not verify_signature(signature, obj, user_public_key):
          return jsonify({'message': 'Review is not authentic.'}), 401

        doc = db_session.query(Document).filter(Document.user_id==logged_in_user).filter(Document.restaurant_name==data.get('restaurant'))
        if doc:
            doc.review = review
            print(doc.review)

            db_session.commit()
            return jsonify({'message': 'Review added successfully.'}), 200

        return jsonify({'message': 'Restaurant not found.'}), 404 

    return jsonify({'message': 'User not logged in.'}), 404

def users_controller():
    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        users = db_session.query(User).all()
        users_list = [{'User Name': user.username} for user in users]
        return jsonify(users_list), 200
    else:
        return jsonify({"error": "User not logged."}), 404
