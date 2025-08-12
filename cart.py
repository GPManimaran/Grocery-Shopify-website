from flask import Blueprint, session, redirect, url_for, request, render_template, flash
from bson.objectid import ObjectId
from db import users_collection, items_collection

cart_bp = Blueprint('cart', __name__)

@cart_bp.route('/')
def index():
    if 'user_id' not in session:
        flash("Please login first.")
        return redirect(url_for('login'))

    user_id = session['user_id']
    user = users_collection.find_one({'_id': ObjectId(user_id)})
    if not user:
        flash("User not found.")
        return redirect(url_for('login'))

    cart = user.get('cart', [])
    return render_template('cart.html', items=cart)



@cart_bp.route('/cart')
def cart():
    if 'user_id' not in session:
        flash("Please login first.")
        return redirect(url_for('login'))

    user_id = session['user_id']


@cart_bp.route('/add_to_cart', methods=['POST'])
def add_to_cart():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    item_id = request.form.get('item_id')
    user_id = session['user_id']

    user = users_collection.find_one({'_id': ObjectId(user_id)})
    cart = user.get('cart', [])

    for item in cart:
        if item['item_id'] == item_id:
            item['qty'] += 1
            break
    else:
        # For adding new item
        db_item = items_collection.find_one({'_id': ObjectId(item_id)})
        if db_item:
            cart.append({
                'item_id': item_id,
                'name': db_item['name'],
                'price': db_item['price'],
                'qty': 1
            })

    users_collection.update_one({'_id': ObjectId(user_id)}, {'$set': {'cart': cart}})
    return redirect(url_for('dashboard'))

@cart_bp.route('/cart')
def view_cart():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user = users_collection.find_one({'_id': ObjectId(session['user_id'])})
    items = user.get('cart', [])
    return render_template('cart.html', items=items)

@cart_bp.route('/update_cart', methods=['POST'])
def update_cart():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    user_id = session['user_id']
    updates = request.form

    user = users_collection.find_one({'_id': ObjectId(user_id)})
    cart = user.get('cart', [])

    for item in cart:
        key = f"qty-{item['item_id']}"
        if key in updates:
            try:
                item['qty'] = int(updates[key])
            except ValueError:
                pass

    users_collection.update_one({'_id': ObjectId(user_id)}, {'$set': {'cart': cart}})
    return redirect(url_for('cart.view_cart'))
