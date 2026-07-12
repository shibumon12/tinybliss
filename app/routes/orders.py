from flask import Blueprint, render_template
from flask_login import login_required, current_user
from app.models import Order

orders_bp = Blueprint("orders", __name__)

@orders_bp.route("/")
@login_required
def history():
    orders = Order.query.filter_by(user_id=current_user.id).order_by(Order.created_at.desc()).all()
    return render_template("orders/history.html", orders=orders)