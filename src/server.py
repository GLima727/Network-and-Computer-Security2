from flask import Flask, jsonify, request, session
from init_db import Document, User, Session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

db_session = Session()

@app.post('/login')
def login():
    data = request.get_json()
    if not data or 'usr' not in data or 'pswd' not in data:
        return jsonify({'message': 'Invalid request. Provide username and password in JSON.'}), 400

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

        return jsonify(document_list)
    else:
        return jsonify({"error": "User not logged."}), 404

if __name__ == '__main__':
    app.run(host="localhost", port=8000, debug=True)