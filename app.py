from dataclasses import dataclass

from flask import Flask, render_template,request,redirect,session,flash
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
    stock = db.Column(db.Integer, default=10)

class User(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    username = db.Column(db.String(80),unique=True)
    password_hash = db.Column(db.String(200))

class Order(db.Model):
    id = db.Column(db.Integer,primary_key=True)
    user_id = db.Column(db.Integer)
    product_id = db.Column(db.Integer)
    quantity = db.Column(db.Integer)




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
            flash("用户名已存在")
            return redirect("/register")
        hash = generate_password_hash(password)
        u = User(username=username,password_hash=hash)
        db.session.add(u)
        db.session.commit()
        flash("注册成功,请登录")
        return redirect("/login")

@app.route("/register")
def register_page():
    return render_template("register.html")

@app.route("/login",methods=["POST"])
def login():
    username = request.form.get("username")
    password = request.form.get("password")
    user = User.query.filter_by(username=username).first()
    if user is None:
        flash("您输入的用户名不存在")
        return redirect("/login")
    if check_password_hash(user.password_hash,password):
        session["user_id"]=user.id
        session["username"]=user.username
        return redirect("/")
    return"密码错误"

@app.route("/login")
def login_page():
    return render_template("login.html")

@app.route("/logout")
def logout():
    session.clear()
    return redirect("/")

@app.route("/order/<int:product_id>",methods=["POST"])
def order(product_id):
    user_id = session.get("user_id")
    if user_id is None:
        return"请登陆后进行操作!"
    product = Product.query.get(product_id)
    if product is None:
        return"没有相关商品的搜索结果哦~"
    quantity = int(request.form.get("quantity"))
    if quantity > product.stock:
        return"库存不足"
    try:
        product.stock -= quantity
        order = Order(user_id=user_id,product_id=product_id,quantity=quantity)
        db.session.add(order)
        db.session.commit()
    except:
        db.session.rollback()
        return"下单失败,请重试"
    return"下单成功"




if __name__ == "__main__":
    app.run(debug=True,port=5003)