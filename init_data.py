from app import app,db,Product
with app.app_context():
    p1 = Product(name="miumiu发卡",price=3000,description="天然皮革制作,miumiu经典logo",image="https://via.placeholder.com/300",stock=10)
    db.session.add(p1)

    p2 = Product(name="小星星项链",price=157,description="甄选足金打造",image="https://via.placeholder.com/300",stock=5)
    db.session.add(p2)

    p3 = Product(name="旗袍",price=169,description="古法旗袍",image="https://via.placeholder.com/300",stock=2)
    db.session.add(p3)

    db.session.commit()