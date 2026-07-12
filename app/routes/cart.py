from flask import Blueprint, render_template, redirect, url_for, flash, request, jsonify
from flask_login import login_required, current_user
from app import db
from app.models import CartItem, Product

cart_bp = Blueprint("cart", __name__)

@cart_bp.route("/")
@login_required
def view():
    items    = CartItem.query.filter_by(user_id=current_user.id).all()
    subtotal = sum(item.product.price * item.quantity for item in items)
    shipping = 0 if subtotal >= 5000 else 299
    total    = subtotal + shipping
    return render_template("cart/cart.html", items=items, subtotal=subtotal, shipping=shipping, total=total)

@cart_bp.route("/add/<int:product_id>", methods=["POST"])
@login_required
def add(product_id):
    product = Product.query.get_or_404(product_id)
    qty     = int(request.form.get("quantity", 1))
    item    = CartItem.query.filter_by(user_id=current_user.id, product_id=product_id).first()
    if item:
        item.quantity = min(item.quantity + qty, product.stock)
    else:
        item = CartItem(user_id=current_user.id, product_id=product_id, quantity=qty)
        db.session.add(item)
    db.session.commit()
    flash(f"'{product.name}' added to your bag.", "success")
    return redirect(url_for("cart.view"))

@cart_bp.route("/remove/<int:item_id>", methods=["POST"])
@login_required
def remove(item_id):
    item = CartItem.query.filter_by(id=item_id, user_id=current_user.id).first_or_404()
    db.session.delete(item)
    db.session.commit()
    flash("Item removed.", "info")
    return redirect(url_for("cart.view"))

@cart_bp.route("/count")
@login_required
def count():
    n = CartItem.query.filter_by(user_id=current_user.id).count()
    return jsonify({"count": n})