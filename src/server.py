import json
from flask import Flask, jsonify, request, session
from init_db import Document, User, Session
from security_library.algos import verify_review

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

db_session = Session()

@app.post('/login')
def login():
    # auth = request.authorization

    # if auth:
    #     usr = auth.username
    #     pswd = auth.password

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


@app.get('/documents')
def documents():
    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        documents = db_session.query(Document).filter_by(user_id=logged_in_user).all()
        document_list = []
        for doc in documents:
            document_info = {
                "Document Name": doc.document_name,
                "Text": doc.protected_document
            }
            document_list.append(document_info)

        return jsonify(document_list), 200
    else:
        return jsonify({"error": "User not logged."}), 404
    
@app.post('/review')
def review():
    data = request.get_json()
    if not data or 'restaurant' not in data or 'review' not in data:
        return jsonify({'message': 'Invalid request. Provide restaurant: name and review: value in JSON.'}), 400

    logged_in_user = session.get('logged_in_user')

    if logged_in_user:

        user_public_key = db_session.query(User).filter_by(id=logged_in_user).first().public_key
        print(user_public_key)
        print("HDWAUWWWWWWWWWWWWWWWWWWWWWWWWWWW")
        review = data.get('review')
        if(not verify_review(review, user_public_key)):
            return jsonify({'message': 'Review is not authentic.'}), 401

        documents = db_session.query(Document).filter_by(user_id=logged_in_user).all()
        for doc in documents:
            restaurant_json = json.loads(doc.protected_document)
            
            rest_name = restaurant_json['restaurantInfo']['restaurant']
            print(f"The restaurant name is: {rest_name}")
    
            if rest_name == data.get('restaurant'):
                doc.review = data.get('review')
                db_session.commit()
                return jsonify({'message': 'Review added successfully.'}), 200
            
        return jsonify({'message': 'Restaurant not found.'}), 404 
    
    return jsonify({'message': 'User not logged in.'}), 404          
                
@app.get('/users')
def users():
    logged_in_user = session.get('logged_in_user')

    if logged_in_user:
        users = db_session.query(User).all()
        users_list = []
        for user in users:
            user_name = {
                "User Name": user.username
            }
            users_list.append(user_name)

        return jsonify(users_list), 200
    else:
        return jsonify({"error": "User not logged."}), 404

if __name__ == '__main__':
    app.run(debug=True, host='192.168.0.10', port=8000)