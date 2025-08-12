# app.py
from flask import Flask, render_template, request, redirect, url_for, flash, session, jsonify
from flask_pymongo import PyMongo
from bson.objectid import ObjectId
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'secretkey'
app.config['MONGO_URI'] = 'mongodb://localhost:27017/groceryDB'
mongo = PyMongo(app)
users_col = mongo.db.users
item_col = mongo.db.items
@app.route('/')
def login():
    return render_template('login.html')


@app.route('/login', methods=['GET', 'POST'])
def login_user():
    if request.method == 'POST':
        users = mongo.db.users
        if 'username' not in request.form or 'password' not in request.form:
            flash("Username and password are required")
            return redirect(url_for('login'))
        user = users.find_one({'username': request.form['username']})
        if user and user['password'] == request.form['password']:
            session['user_id'] = str(user['_id']) # convert ObjectId to string
            session['username'] = user['username']
            return redirect(url_for('dashboard'))
        else:
            flash("Invalid credentials")
    return render_template('login.html')
     

@app.route('/register')
def register():
    return render_template('register.html')

@app.route('/register', methods=['POST'])
def register_user():
    users = mongo.db.users
    users.insert_one({
        'username': request.form['username'],
        'email': request.form['email'],
        'phone': request.form['phone'],
        'gender': request.form['gender'],
        'password': request.form['password'],
        "Datetime": datetime.now()
    })
    flash('Registration successful. Please login.')
    return redirect(url_for('login'))

def get_all_items():
    return [
        {'id': 1, 'name': 'Apples', 'price': 50, 'category': 'Fruits', 'image_url': 'https://w0.peakpx.com/wallpaper/160/130/HD-wallpaper-apples-fruit-ripe-red-apples-fresh-fruit-apple.jpg'},
        {'id': 2, 'name': 'Bananas', 'price': 30, 'category': 'Fruits', 'image_url': 'https://www.allrecipes.com/thmb/lc7nSL9L5zMHXz9t6PMAVm9biNM=/1500x0/filters:no_upscale():max_bytes(150000):strip_icc()/ar-new-banana-adobe-ar-2x1-917fdde58d194b529b41042ebff1c031.jpg'},
        {'id': 3, 'name': 'Milk', 'price': 60, 'category': 'Dairy', 'image_url': 'https://w0.peakpx.com/wallpaper/458/890/HD-wallpaper-dairy-product-glass-nice-others-drink-milk-dairy.jpg'},
        {'id': 4, 'name': 'Bread', 'price': 40, 'category': 'Bakery', 'image_url': 'https://defencebakery.in/cdn/shop/files/Multi_Grain_Bread.jpg?v=1729155610&width=1500'},
        {'id': 5, 'name': 'Tomato', 'price': 60, 'category': 'Vegetables', 'image_url': 'https://www.greendna.in/cdn/shop/products/tomatohyb_1200x1200.jpg?v=1671692873'},
        {'id': 6, 'name': 'Cheese', 'price': 80, 'category': 'Dairy', 'image_url': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ8sO_RnSvtEgocGVGsyyUvgw5J9RV20rINM1iud5MaY9W3i8ZyFlHtEVyMIRGPXeFSbKk&usqp=CAU'},
        {'id': 7, 'name': 'Chicken', 'price': 150, 'category': 'Meat', 'image_url': 'https://img.freepik.com/free-photo/top-view-fresh-chicken-with-tomatoes-pepper-dark-blue-surface_179666-44622.jpg?semt=ais_hybrid&w=740'},
        {'id': 8, 'name': 'Ginger', 'price': 90, 'category': 'Spices', 'image_url': 'https://static.vecteezy.com/system/resources/thumbnails/026/659/005/small_2x/ai-generated-ai-generative-ginger-root-vegetable-organic-eco-food-nutrition-culinary-spicy-healthy-fresh-herb-graphic-art-photo.jpg'},
        {'id': 9, 'name': 'Pickles', 'price': 49, 'category': 'Condiments', 'image_url': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRj5OdTGhpmfGOx5gWE_D1b14ybBVEhgv26Gg&s'},
        {'id': 10, 'name': 'Oil', 'price': 169, 'category': 'Cooking', 'image_url': 'https://naturesecstasy.com/wp-content/uploads/2021/04/coconut-oil521.jpg'},
        {'id': 11, 'name': 'Spices', 'price': 40, 'category': 'Spices', 'image_url': 'https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcSAlXlClrFvyn-3pftcN1QYHmygymjyPS1wEf-I9TQ34BB6FhVcMaaHC5oe3622KR-QfDU&usqp=CAU'},
        {'id': 12, 'name': 'Salt', 'price': 20, 'category': 'Condiments','image_url': 'https://t3.ftcdn.net/jpg/01/99/90/94/360_F_199909433_VWfq94a6BYtepSIJczsxykqAYuFVEX1Z.jpg'},
        {'id': 13, 'name': 'Sugar', 'price': 80, 'category': 'Condiments', 'image_url': 'https://media.gettyimages.com/id/161935143/photo/tea-spoon-of-sugar.jpg?s=612x612&w=gi&k=20&c=ejjyHUs2LEMp5MXl7HuNrW-MYoBcn654tfUTBxtLdKM='},
        {'id': 14, 'name': 'Nuts', 'price': 259, 'category': 'Snacks', 'image_url': 'https://c4.wallpaperflare.com/wallpaper/16/277/197/food-nuts-gallery-wallpaper-preview.jpg'},
        {'id': 15, 'name': 'Rice', 'price': 100, 'category': 'Grains', 'image_url': 'https://img.freepik.com/free-photo/sack-white-rice-wooden-spoon-place-wooden-floor_1150-34314.jpg?semt=ais_hybrid&w=740'},
        {'id': 16, 'name': 'Pulses', 'price': 120, 'category': 'Legumes', 'image_url': 'https://media.istockphoto.com/id/637856490/photo/various-legumes.jpg?s=612x612&w=0&k=20&c=Zk7TiC0eMeNc9C2kfjBz9mMxt_qWppqITELmkaQ4Mrg='},
        {'id': 17, 'name': 'Vegetables', 'price': 70, 'category': 'Vegetables', 'image_url': 'https://wallpapers.com/images/featured/vegetables-pictures-qs8trfk65nvldcyr.jpg'},
        {'id': 18, 'name': 'Fruits', 'price': 90, 'category': 'Fruits', 'image_url': 'https://images4.alphacoders.com/271/271158.jpg'},
        {'id': 19, 'name': 'Snacks', 'price': 150, 'category': 'Snacks', 'image_url': 'https://www.shutterstock.com/image-photo/indian-snack-chakli-chakali-murukku-260nw-498684349.jpg'},
        {'id': 20, 'name': 'Beverages', 'price': 200, 'category': 'Beverages', 'image_url': 'https://static.vecteezy.com/system/resources/thumbnails/026/500/574/small_2x/summer-refreshing-beverages-photo.jpg'}
    ]
 
@app.route('/dashboard')
@app.route('/category/<category_name>')
def dashboard(category_name=None):
    if 'username' not in session:
        return redirect(url_for('login'))
    all_items = get_all_items()
    items = [item for item in all_items if item['category'].lower() == category_name.lower()] if category_name else all_items

    wishlist_doc = mongo.db.wishlists.find_one({'user_id': session['user_id']})
    wishlist_ids = [item['item_id'] for item in wishlist_doc['items']] if wishlist_doc else []

    return render_template('dashboard.html', items=items, wishlist_ids=wishlist_ids)


@app.route('/toggle_wishlist', methods=['POST'])
def toggle_wishlist():
    if 'user_id' not in session:
        return 'Unauthorized', 401

    data = request.get_json()
    if not data or 'item_id' not in data:
        return 'Bad Request', 400

    user_id = session['user_id']
    item_id = str(data['item_id'])  # Always store as string for consistency

    wishlist_doc = mongo.db.wishlists.find_one({'user_id': user_id})
    if wishlist_doc:
        existing_items = wishlist_doc.get('items', [])
        item_exists = any(item['item_id'] == item_id for item in existing_items)

        if item_exists:
            mongo.db.wishlists.update_one(
                {'user_id': user_id},
                {'$pull': {'items': {'item_id': item_id}}}
            )
        else:
            mongo.db.wishlists.update_one(
                {'user_id': user_id},
                {'$push': {'items': {'item_id': item_id}}}
            )
    else:
        mongo.db.wishlists.insert_one({
            'user_id': user_id,
            'items': [{'item_id': item_id}]
        })

    return '', 204

@app.route('/wishlist')
def wishlist():
    if 'user_id' not in session:
        return redirect('/login')

    all_items = get_all_items()
    wishlist_doc = mongo.db.wishlists.find_one({'user_id': session['user_id']})
    item_ids = [i['item_id'] for i in wishlist_doc['items']] if wishlist_doc else []

    wishlist_items = [item for item in all_items if str(item['id']) in item_ids]

    return render_template('wishlist.html', items=wishlist_items)

@app.route('/remove_from_wishlist', methods=['POST'])
def remove_from_wishlist():
    if 'user_id' not in session:
        return redirect('/login')

    item_id = request.form['item_id']
    mongo.db.wishlists.update_one(
        {'user_id': session['user_id']},
        {'$pull': {'items': {'item_id': item_id}}}
    )
    return redirect('/wishlist')

@app.route('/profile', methods=['GET'])
def profile():
    if 'username' not in session:
        return redirect(url_for('login'))

    user = mongo.db.users.find_one({'username': session['username']})
    return render_template('profile.html', user=user)


@app.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    if 'user_id' not in session:
        return jsonify({"status": "error", "message": "Login required"}), 401

    data = request.json
    item_id = data.get('item_id')
    name = data.get('name')
    price = data.get('price')
    image_url = data.get('image_url')
    qty = data.get('qty', 1)

    existing_item = mongo.db.cart.find_one({"user_id": session['user_id'], "item_id": item_id})
    if existing_item:
        mongo.db.cart.update_one(
            {"_id": existing_item["_id"]},
            {"$inc": {"qty": qty}}
        )
    else:
        mongo.db.cart.insert_one({
            "user_id": session['user_id'],
            "item_id": item_id,
            "name": name,
            "price": price,
            "image_url": image_url,
            "qty": qty
        })

    return jsonify({"status": "success"})



@app.route('/update_cart', methods=['POST'])
def update_cart():
    if 'username' not in session:
        return jsonify({'success': False}), 401

    data = request.json
    item_id = data.get("item_id")
    quantity = int(data.get("quantity", 1))

    user = users_col.find_one({"username": session['username']})
    cart = user.get("cart", [])

    for c in cart:
        if c["item_id"] == item_id:
            c["quantity"] = max(1, quantity)  # Prevent zero quantity
            break

    users_col.update_one({"username": session['username']}, {"$set": {"cart": cart}})
    total = sum(item["price"] * item["quantity"] for item in cart)

    return jsonify({"success": True, "cart": cart, "total": total})


# @app.route('/update_cart_item', methods=['POST'])
# def update_cart_item():
#     if 'user_id' not in session:
#         return jsonify({'message': 'Please log in first'}), 401

#     data = request.get_json()
#     if not data or not all(k in data for k in ['item_id', 'qty']):
#         return jsonify({'message': 'Invalid data'}), 400

#     user_id = session['user_id']
#     item_id = data['item_id']
#     qty = int(data['qty'])

#     cart = mongo.db.carts.find_one({'user_id': user_id})
#     if not cart:
#         return jsonify({'message': 'Cart not found'}), 404

#     updated_items = []
#     for item in cart['items']:
#         if item['item_id'] == item_id:
#             if qty > 0:
#                 item['qty'] = qty  # update quantity
#             # if qty <= 0, item will be removed
#         if qty > 0 or item['item_id'] != item_id:
#             updated_items.append(item)

#     mongo.db.carts.update_one({'user_id': user_id}, {'$set': {'items': updated_items}})
#     return jsonify({'message': 'Cart updated successfully'})

@app.route('/cart')
def cart():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    items = list(mongo.db.cart.find({"user_id": session['user_id']}))
    return render_template('cart.html', items=items)


@app.route('/remove_from_cart', methods=['POST'])
def remove_from_cart():
    if 'user_id' not in session:
        return jsonify({"status": "error", "message": "Login required"}), 401

    data = request.json
    mongo.db.cart.delete_one({
        "user_id": session['user_id'],
        "item_id": data.get("item_id")
    })
    return jsonify({"status": "removed"})


@app.route('/logout')
def logout():
    session.pop('username', None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)