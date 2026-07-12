from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app import db, login_manager

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

class User(db.Model, UserMixin):
    __tablename__ = "users"
    id            = db.Column(db.Integer, primary_key=True)
    name          = db.Column(db.String(120), nullable=False)
    email         = db.Column(db.String(200), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    phone         = db.Column(db.String(20))
    is_admin      = db.Column(db.Boolean, default=False)
    is_active     = db.Column(db.Boolean, default=True)
    created_at    = db.Column(db.DateTime, default=datetime.utcnow)
    orders        = db.relationship("Order", backref="customer", lazy="dynamic")
    cart_items    = db.relationship("CartItem", backref="user", lazy="dynamic")

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Category(db.Model):
    __tablename__ = "categories"
    id          = db.Column(db.Integer, primary_key=True)
    name        = db.Column(db.String(100), unique=True, nullable=False)
    slug        = db.Column(db.String(120), unique=True, nullable=False)
    description = db.Column(db.Text)
    is_active   = db.Column(db.Boolean, default=True)
    products    = db.relationship("Product", backref="category", lazy="dynamic")

class Product(db.Model):
    __tablename__  = "products"
    id             = db.Column(db.Integer, primary_key=True)
    name           = db.Column(db.String(200), nullable=False)
    slug           = db.Column(db.String(220), unique=True, nullable=False)
    description    = db.Column(db.Text)
    story          = db.Column(db.Text)
    price          = db.Column(db.Numeric(12, 2), nullable=False)
    compare_price  = db.Column(db.Numeric(12, 2))
    stock          = db.Column(db.Integer, default=0)
    sku            = db.Column(db.String(100), unique=True)
    metal          = db.Column(db.String(100))
    gemstone       = db.Column(db.String(100))
    hallmark       = db.Column(db.String(100))
    weight_grams   = db.Column(db.Numeric(8, 2))
    is_active      = db.Column(db.Boolean, default=True)
    is_featured    = db.Column(db.Boolean, default=False)
    created_at     = db.Column(db.DateTime, default=datetime.utcnow)
    category_id    = db.Column(db.Integer, db.ForeignKey("categories.id"), nullable=False)
    images         = db.relationship("ProductImage", backref="product", lazy="dynamic", cascade="all, delete-orphan")
    cart_items     = db.relationship("CartItem", backref="product", lazy="dynamic", cascade="all, delete-orphan")
    order_items    = db.relationship("OrderItem", backref="product", lazy="dynamic")

    @property
    def primary_image(self):
        img = self.images.filter_by(is_primary=True).first()
        return img.url if img else "/static/images/placeholder.jpg"
    @property
    def in_stock(self):
        return self.stock > 0

class ProductImage(db.Model):
    __tablename__ = "product_images"
    id         = db.Column(db.Integer, primary_key=True)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    url        = db.Column(db.String(300), nullable=False)
    alt_text   = db.Column(db.String(200))
    is_primary = db.Column(db.Boolean, default=False)
    sort_order = db.Column(db.Integer, default=0)

class CartItem(db.Model):
    __tablename__ = "cart_items"
    id         = db.Column(db.Integer, primary_key=True)
    user_id    = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    quantity   = db.Column(db.Integer, default=1)
    added_at   = db.Column(db.DateTime, default=datetime.utcnow)

class Order(db.Model):
    __tablename__  = "orders"
    STATUS         = ["pending","confirmed","processing","shipped","delivered","cancelled"]
    id             = db.Column(db.Integer, primary_key=True)
    order_number   = db.Column(db.String(20), unique=True, nullable=False)
    user_id        = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    status         = db.Column(db.String(20), default="pending")
    subtotal       = db.Column(db.Numeric(12, 2), nullable=False)
    shipping_fee   = db.Column(db.Numeric(12, 2), default=0)
    tax            = db.Column(db.Numeric(12, 2), default=0)
    total          = db.Column(db.Numeric(12, 2), nullable=False)
    ship_name      = db.Column(db.String(120))
    ship_line1     = db.Column(db.String(200))
    ship_city      = db.Column(db.String(100))
    ship_state     = db.Column(db.String(100))
    ship_pincode   = db.Column(db.String(20))
    ship_country   = db.Column(db.String(100))
    payment_method = db.Column(db.String(50))
    payment_id     = db.Column(db.String(200))
    created_at     = db.Column(db.DateTime, default=datetime.utcnow)
    items          = db.relationship("OrderItem", backref="order", lazy="dynamic", cascade="all, delete-orphan")

class OrderItem(db.Model):
    __tablename__ = "order_items"
    id           = db.Column(db.Integer, primary_key=True)
    order_id     = db.Column(db.Integer, db.ForeignKey("orders.id"), nullable=False)
    product_id   = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    product_name = db.Column(db.String(200))
    quantity     = db.Column(db.Integer, nullable=False)
    unit_price   = db.Column(db.Numeric(12, 2), nullable=False)
    line_total   = db.Column(db.Numeric(12, 2), nullable=False)