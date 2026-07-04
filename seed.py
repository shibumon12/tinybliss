import sys, os
sys.path.insert(0, r'C:\tinybliss')
os.chdir(r'C:\tinybliss')

from app import create_app, db
from app.models import User, Category, Product, ProductImage

app = create_app()

CATEGORIES = [
    {"name": "Rings",     "slug": "rings",     "description": "Solitaires, bands and stackables"},
    {"name": "Necklaces", "slug": "necklaces", "description": "Pendants, chains and statements"},
    {"name": "Earrings",  "slug": "earrings",  "description": "Studs, hoops and drops"},
    {"name": "Bracelets", "slug": "bracelets", "description": "Tennis, bangles and charms"},
    {"name": "Anklets",   "slug": "anklets",   "description": "Delicate foot jewellery"},
    {"name": "Pendants",  "slug": "pendants",  "description": "Statement pendants and lockets"},
]

PRODUCTS = [
    {"name":"Eternal Rose Diamond Ring","slug":"eternal-rose-diamond-ring",
     "description":"A breathtaking solitaire set in 18K rose gold with a 0.50ct VS2 diamond.",
     "story":"Inspired by the first light of dawn.","price":95000,"compare_price":110000,
     "stock":5,"sku":"TB-RNG-001","metal":"18K Rose Gold","gemstone":"Diamond 0.50ct VS2",
     "hallmark":"BIS 750","weight_grams":4.2,"category":"rings","is_featured":True},
    {"name":"Celestial Sapphire Pendant","slug":"celestial-sapphire-pendant",
     "description":"A midnight-blue Ceylon sapphire on an 18K white gold chain.",
     "story":"A fragment of the night sky.","price":68000,"compare_price":None,
     "stock":8,"sku":"TB-NEC-001","metal":"18K White Gold","gemstone":"Ceylon Sapphire 1.2ct",
     "hallmark":"BIS 750","weight_grams":5.8,"category":"necklaces","is_featured":True},
    {"name":"Lotus Emerald Drop Earrings","slug":"lotus-emerald-drop-earrings",
     "description":"Colombian emerald drops in a lotus petal setting of 22K gold.",
     "story":"The lotus — a symbol of purity.","price":42000,"compare_price":50000,
     "stock":12,"sku":"TB-EAR-001","metal":"22K Yellow Gold","gemstone":"Colombian Emerald",
     "hallmark":"BIS 916","weight_grams":7.1,"category":"earrings","is_featured":True},
    {"name":"Pearl Cascade Bracelet","slug":"pearl-cascade-bracelet",
     "description":"Freshwater baroque pearls linked by 18K yellow gold connectors.",
     "story":None,"price":28000,"compare_price":None,
     "stock":15,"sku":"TB-BRC-001","metal":"18K Yellow Gold","gemstone":"Baroque Freshwater Pearls",
     "hallmark":"BIS 750","weight_grams":12.5,"category":"bracelets","is_featured":False},
]

with app.app_context():
    db.create_all()
    if not User.query.filter_by(email="admin@tinybliss.com").first():
        admin = User(name="TinyBliss Admin", email="admin@tinybliss.com", is_admin=True)
        admin.set_password("TinyBliss@123")
        db.session.add(admin)
        print("  + Admin: admin@tinybliss.com / TinyBliss@123")

    cat_map = {}
    for c in CATEGORIES:
        ex = Category.query.filter_by(slug=c["slug"]).first()
        if not ex:
            cat = Category(**c, is_active=True)
            db.session.add(cat); db.session.flush()
            cat_map[c["slug"]] = cat
            print(f"  + Category: {c['name']}")
        else:
            cat_map[c["slug"]] = ex

    for p in PRODUCTS:
        if Product.query.filter_by(slug=p["slug"]).first():
            continue
        cat_slug = p.pop("category")
        product = Product(**p, category_id=cat_map[cat_slug].id, is_active=True)
        db.session.add(product); db.session.flush()
        db.session.add(ProductImage(product_id=product.id,
            url="/static/images/placeholder.jpg", alt_text=product.name, is_primary=True))
        print(f"  + Product: {product.name}")

    db.session.commit()
    print("\nTinyBliss seeded! Admin: admin@tinybliss.com / TinyBliss@123")