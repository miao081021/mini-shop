from flask import Flask, render_template,request,redirect,session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash,check_password_hash

app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///product.db"
db = SQLAlchemy(app)
app.secret_key = "mini-shop-dev-key-2026"

class Product(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    name = db.Column(db.String(100))
    price = db.Column(db.Float)
    description = db.Column(db.String(500))
    image = db.Column(db.String(200))

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(80),unique=True)
    password_hash = db.Column(db.String(200))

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

@app.route("/register",methods=["POST"])
def register():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")
        if User.query.filter_by(username=username).first():
            return "用户名已存在"
        hash = generate_password_hash(password)
        u = User(username=username,password_hash=hash)
        db.session.add(u)
        db.session.commit()
        return redirect("/login")

@app.route("/login",methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    user = User.query.filter_by(username=username).first()
    if user is None:
        return "您输入的用户名不存在"
    if check_password_hash(user.password_hash,password):
        session["user_id"]=user.id
        return redirect("/")
    return"密码错误"

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")


if __name__ == "__main__":
    app.run(debug=True,port=5003)