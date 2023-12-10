from flask import Flask, jsonify, request, render_template, session
from create_database import Restaurant, User, Session

app = Flask(__name__)
app.secret_key = 'your_secret_key_here'

db_session = Session()

@app.route('/restaurant/api', methods=['GET'])
def get_restaurant_data():
    users = db_session.query(User).all()
    restaurants = db_session.query(Restaurant).all()

    user_data = [
        {
            'id': user.id,
            'username': user.username,
            'password': user.password,
            'private_key': user.private_key
        }
        for user in users
    ]

    restaurant_data = [
        {
            'id': restaurant.id,
            'restaurant_name': restaurant.restaurant_name,
            'protected_document': restaurant.protected_document,
            'public_key': restaurant.public_key
        }
        for restaurant in restaurants
    ]

    return jsonify({
        'users': user_data,
        'restaurants': restaurant_data
    })

@app.route('/restaurant', methods=['GET'])
def render_index():
    return render_template('index.html')

@app.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not (username and password):
        return jsonify({'message': 'Username and password are required!'}), 400

    new_user = User(username=username, password=password)
    db_session.add(new_user)
    db_session.commit()


    #generate keys for new user

    return jsonify({'message': 'Registration successful!'}), 200

@app.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    login_username = data.get('loginUsername')
    login_password = data.get('loginPassword')

    if not (login_username and login_password):
        return jsonify({'message': 'Username and password are required!'}), 400

    user = db_session.query(User).filter_by(username=login_username, password=login_password).first()

    if user:
        session['logged_in_user'] = user.username
        return jsonify({'message': 'Login successful!'}), 200
    else:
        return jsonify({'message': 'Login failed! Invalid credentials.'}), 401

@app.route('/login_page')
def login_page():
    return render_template('login.html')

@app.route('/get_user_info', methods=['POST'])
def get_user_info():

    logged_in_username = session.get('logged_in_user')  # Retrieve last logged-in username from the db_session
    print(logged_in_username)
    user = db_session.query(User).filter_by(username=logged_in_username).first()

    if user:
        user_data = {
            'id': user.id,
            'username': user.username,
            'password': user.password,
            'private_key': user.private_key
        }
        return jsonify({'user': user_data}), 200
    else:
        return jsonify({'user': None}), 404
    
@app.route('/user_page')
def user_page():
    return render_template('user.html')  

if __name__ == '__main__':
    app.run(debug=True)