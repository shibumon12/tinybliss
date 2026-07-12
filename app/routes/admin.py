from flask import Blueprint, render_template, abort
from flask_login import login_required, current_user
from app.models import Product, Order, User
from app import db

admin_bp = Blueprint("admin", __name__)

def admin_required(f):
    from functools import wraps
    @wraps(f)
    def decorated(*args, **kwargs):
        if not current_user.is_authenticated or not current_user.is_admin:
            abort(403)
        return f(*args, **kwargs)
    return decorated

@admin_bp.route("/")
@login_required
@admin_required
def dashboard():
    stats = {
        "products": Product.query.count(),
        "orders":   Order.query.count(),
        "users":    User.query.count(),
        "revenue":  db.session.query(db.func.sum(Order.total)).scalar() or 0,
    }
    return render_template("admin/dashboard.html", stats=stats)