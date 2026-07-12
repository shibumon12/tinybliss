from flask import Blueprint, render_template
from app.models import Product, Category

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    featured     = Product.query.filter_by(is_featured=True, is_active=True).limit(8).all()
    categories   = Category.query.filter_by(is_active=True).all()
    new_arrivals = Product.query.filter_by(is_active=True).order_by(Product.created_at.desc()).limit(4).all()
    return render_template("main/index.html", featured=featured, categories=categories, new_arrivals=new_arrivals)

@main_bp.route("/about")
def about():
    return render_template("main/about.html")

@main_bp.route("/contact")
def contact():
    return render_template("main/contact.html")