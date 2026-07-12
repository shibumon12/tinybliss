from flask import Blueprint, render_template, request
from app.models import Product, Category

products_bp = Blueprint("products", __name__)

@products_bp.route("/")
def listing():
    page          = request.args.get("page", 1, type=int)
    category_slug = request.args.get("category")
    sort          = request.args.get("sort", "newest")
    search        = request.args.get("q", "").strip()
    query         = Product.query.filter_by(is_active=True)

    if category_slug:
        cat   = Category.query.filter_by(slug=category_slug).first_or_404()
        query = query.filter_by(category_id=cat.id)
    else:
        cat = None

    if search:
        query = query.filter(Product.name.ilike(f"%{search}%"))

    sort_map = {
        "newest":     Product.created_at.desc(),
        "price_asc":  Product.price.asc(),
        "price_desc": Product.price.desc(),
    }
    query      = query.order_by(sort_map.get(sort, Product.created_at.desc()))
    pagination = query.paginate(page=page, per_page=12, error_out=False)
    categories = Category.query.filter_by(is_active=True).all()
    return render_template("products/listing.html",
        products=pagination.items, pagination=pagination,
        categories=categories, active_category=cat, sort=sort, search=search)

@products_bp.route("/<slug>")
def detail(slug):
    product = Product.query.filter_by(slug=slug, is_active=True).first_or_404()
    related = Product.query.filter_by(category_id=product.category_id, is_active=True)                           .filter(Product.id != product.id).limit(4).all()
    return render_template("products/detail.html", product=product, related=related)