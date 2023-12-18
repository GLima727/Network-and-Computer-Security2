import json
from flask import jsonify, request, session

from src.security_library.algos import verify_signature
from ..bd_session import Document, User, Base, Session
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
    data = request.get_json()
    if not data or 'restaurant' not in data or 'reviewStar' not in data or 'reviewText' not in data or 'signature' not in data:
        return jsonify({'message': 'Invalid request. Provide restaurant: name and review: value in JSON.'}), 400

    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        obj = {"restaurant" : data.get('restaurant'), "reviewStar" : data.get('reviewStar'), "reviewText" : data.get('reviewText')}
        signature = data.get("signature")
        reviewStar = data.get('reviewStar')
        reviewText = data.get('reviewText')
        user_public_key = db_session.query(User).filter_by(id=logged_in_user).first().public_key

        if not verify_signature(signature, obj, user_public_key):
          return jsonify({'message': 'Review is not authentic.'}), 401

        doc = db_session.query(Document).filter_by(user_id=logged_in_user, restaurant_name=data.get('restaurant')).first()
        if doc:
            doc.review_star = reviewStar
            doc.review_text = reviewText

            db_session.commit()
            return jsonify({'message': 'Review added successfully.'}), 200

        return jsonify({'message': 'Restaurant not found.'}), 404 

    return jsonify({'message': 'User not logged in.'}), 404

def reviews_controller():
    data = request.get_json()
    if not data or 'restaurant' not in data:
        return jsonify({'message': 'Invalid request. Provide restaurant: name in JSON.'}), 400

    logged_in_user = session.get('logged_in_user')
    if not logged_in_user:
        return jsonify({"error": "User not logged."}), 404
    
    docs = db_session.query(Document).filter_by(restaurant_name=data.get('restaurant')).all()
    reviews = [{'Star': doc.review_star, 'Description': doc.review_text, 'User': db_session.query(User).filter_by(id=doc.user_id).first().username} for doc in docs if doc.review_star and doc.review_text]
    return jsonify(reviews) , 200

def users_controller():
    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        users = db_session.query(User).all()
        users_list = [{'User Name': user.username} for user in users]
        return jsonify(users_list), 200
    else:
        return jsonify({"error": "User not logged."}), 404
    
def voucher_controller():
    data = request.get_json()
    if not data or 'restaurant' not in data:
        return jsonify({'message': 'Invalid request. Provide voucher value in JSON.'}), 400

    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        document_to_update = db_session.query(Document).filter_by(user_id=logged_in_user, restaurant_name=data.get('restaurant')).first()

        if document_to_update:
            document_to_update.protected_document = None
            db_session.commit()
            return jsonify({'message': 'Voucher redeemed successfully.'}), 200
        else:
            return jsonify({'message': 'Voucher not found.'}), 404
    else:
        return jsonify({"error": "User not logged in."}), 404