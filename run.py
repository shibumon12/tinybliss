import os
from app import create_app, db
from app.models import User, Category, Product, ProductImage

app = create_app()

def init_db():
    with app.app_context():
        # Create all tables
        db.create_all()
        print("Tables created!")

        # Seed if empty
        if not User.query.filter_by(email="admin@tinybliss.com").first():
            admin = User(name="TinyBliss Admin", email="admin@tinybliss.com", is_admin=True)
            admin.set_password("TinyBliss@123")
            db.session.add(admin)

            cats = [
                {"name":"Rings","slug":"rings","description":"Solitaires and bands"},
                {"name":"Necklaces","slug":"necklaces","description":"Pendants and chains"},
                {"name":"Earrings","slug":"earrings","description":"Studs and drops"},
                {"name":"Bracelets","slug":"bracelets","description":"Bangles and charms"},
                {"name":"Anklets","slug":"anklets","description":"Delicate foot jewellery"},
                {"name":"Pendants","slug":"pendants","description":"Statement pendants"},
            ]
            cat_map = {}
            for c in cats:
                cat = Category(**c, is_active=True)
                db.session.add(cat)
                db.session.flush()
                cat_map[c["slug"]] = cat

            products = [
                {"name":"Eternal Rose Diamond Ring","slug":"eternal-rose-diamond-ring",
                 "description":"A breathtaking solitaire in 18K rose gold with 0.50ct VS2 diamond.",
                 "story":"Inspired by the first light of dawn.",
                 "price":95000,"compare_price":110000,"stock":5,"sku":"TB-RNG-001",
                 "metal":"18K Rose Gold","gemstone":"Diamond 0.50ct VS2","hallmark":"BIS 750",
                 "weight_grams":4.2,"category":"rings","is_featured":True},
                {"name":"Celestial Sapphire Pendant","slug":"celestial-sapphire-pendant",
                 "description":"A midnight-blue Ceylon sapphire on 18K white gold chain.",
                 "story":"A fragment of the night sky.",
                 "price":68000,"compare_price":None,"stock":8,"sku":"TB-NEC-001",
                 "metal":"18K White Gold","gemstone":"Ceylon Sapphire 1.2ct","hallmark":"BIS 750",
                 "weight_grams":5.8,"category":"necklaces","is_featured":True},
                {"name":"Lotus Emerald Drop Earrings","slug":"lotus-emerald-drop-earrings",
                 "description":"Colombian emerald drops in lotus petal setting of 22K gold.",
                 "story":"The lotus - a symbol of purity.",
                 "price":42000,"compare_price":50000,"stock":12,"sku":"TB-EAR-001",
                 "metal":"22K Yellow Gold","gemstone":"Colombian Emerald","hallmark":"BIS 916",
                 "weight_grams":7.1,"category":"earrings","is_featured":True},
                {"name":"Pearl Cascade Bracelet","slug":"pearl-cascade-bracelet",
                 "description":"Freshwater baroque pearls linked by 18K yellow gold connectors.",
                 "story":None,"price":28000,"compare_price":None,"stock":15,"sku":"TB-BRC-001",
                 "metal":"18K Yellow Gold","gemstone":"Baroque Freshwater Pearls","hallmark":"BIS 750",
                 "weight_grams":12.5,"category":"bracelets","is_featured":False},
            ]

            for p in products:
                cat_slug = p.pop("category")
                product = Product(**p, category_id=cat_map[cat_slug].id, is_active=True)
                db.session.add(product)
                db.session.flush()
                db.session.add(ProductImage(
                    product_id=product.id,
                    url="/static/images/placeholder.jpg",
                    alt_text=product.name,
                    is_primary=True
                ))

            db.session.commit()
            print("Database seeded! Admin: admin@tinybliss.com / TinyBliss@123")
        else:
            print("Database already seeded.")

# Run on startup
init_db()

if __name__ == "__main__":
    app.run(debug=False)
