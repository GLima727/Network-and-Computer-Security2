from flask import Flask, jsonify, request, render_template
from create_database import RestaurantInfo, MenuItem, Session

app = Flask(__name__)

session = Session()

@app.route('/restaurant/api', methods=['GET'])
def get_all_meal_vouchers():
    # Retrieve all restaurant information including meal vouchers
    restaurants = session.query(RestaurantInfo).all()
    
    # List to store all meal vouchers
    meal_vouchers = []
    
    for restaurant in restaurants:
        meal_voucher = {
            'restaurant': {
                'id': restaurant.id,
                'owner': restaurant.owner,
                'restaurant': restaurant.restaurant
            },
            'meal_voucher': {
                'code': restaurant.meal_voucher_code,
                'description': restaurant.meal_voucher_description
            }
        }
        meal_vouchers.append(meal_voucher)
    print(meal_vouchers)
    return jsonify(meal_vouchers)

@app.route('/restaurant', methods=['GET'])
def render_index():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)