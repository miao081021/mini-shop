from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///product.db"
db = SQLAlchemy(app)

class Product(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)
    description = db.Column(db.String(500))
    image = db.Column(db.String(200))
with app.app_context():
 db.create_all()

@app.route("/")
def list_products():
    products = Product.query.all()
    return render_template("index.html", products=products)

@app.route("/product/<id>")
def id_product(id):
    product = Product.query.get_or_404(id)
    return render_template("detail.html",product=product)

if __name__ == "__main__":
    app.run(debug=True,port=5003)