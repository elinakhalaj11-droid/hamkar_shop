import os
import sqlite3
from flask import Flask, render_template, request, redirect, url_for, session, flash
from markupsafe import escape

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

app = Flask(
    __name__,
    template_folder=os.path.join(BASE_DIR, "templates")
)

app.secret_key = "change-this-to-a-long-random-secret"

# نمونه‌های نمایشی؛ قبل از فروش واقعی، موجودی، قیمت و مجوز فروش را بررسی کنید.
PRODUCTS = [    {"id": 6, "name": "تی‌شرت اسپرت", "category": "clothes", "price": 3000000, "description": "تی‌شرت اسپرت روزمره", "tag": "پوشاک"},
    {"id": 7, "name": "هودی مشکی", "category": "clothes", "price": 650000, "description": "هودی گرم و راحت", "tag": "پوشاک"},
    {"id": 8, "name": "شلوار جین", "category": "clothes", "price": 550000, "description": "شلوار جین روزمره", "tag": "پوشاک"},
    {"id": 1, "name": "مجموعه پیچ‌گوشتی خانگی", "category": "tools", "price": 450000, "description": "مجموعه کاربردی برای تعمیرات سبک خانگی.", "tag": "ابزار فیزیکی"},
    {"id": 2, "name": "متر ۵ متری", "category": "tools", "price": 180000, "description": "متر اندازه‌گیری برای کارهای عمومی.", "tag": "ابزار فیزیکی"},
    {"id": 3, "name": "آچار فرانسه کوچک", "category": "tools", "price": 320000, "description": "ابزار دستی عمومی؛ مشخصات و کیفیت را پیش از خرید بررسی کنید.", "tag": "ابزار فیزیکی"},
    {"id": 4, "name": "بازی نمونه ماجراجویی", "category": "games", "price": 290000, "description": "صفحه معرفی نمونه برای بازی دیجیتال؛ فروش فقط با مجوز معتبر.", "tag": "بازی دیجیتال"},
    {"id": 5, "name": "بازی نمونه مسابقه‌ای", "category": "games", "price": 1000000, "description": "صفحه معرفی نمونه برای بازی دیجیتال؛ فروش فقط با مجوز معتبر.", "tag": "بازی دیجیتال"},
]

def get_cart():
    return session.get("cart", {})

@app.route("/")
def home():
    category = request.args.get("category", "all")
    products = PRODUCTS if category == "all" else [p for p in PRODUCTS if p["category"] == category]
    return render_template("index.html", products=products, category=category)

@app.route("/product/<int:product_id>")
def product(product_id):
    item = next((p for p in PRODUCTS if p["id"] == product_id), None)
    if not item:
        return "محصول پیدا نشد", 404
    return render_template("product.html", product=item)

@app.post("/add/<int:product_id>")
def add_to_cart(product_id):
    if not any(p["id"] == product_id for p in PRODUCTS):
        return "محصول پیدا نشد", 404
    cart = get_cart()
    key = str(product_id)
    cart[key] = cart.get(key, 0) + 1
    session["cart"] = cart
    flash("محصول به سبد خرید اضافه شد.")
    return redirect(request.referrer or url_for("home"))

@app.route("/cart")
def cart():
    cart_items = []
    total = 0
    for product_id, quantity in get_cart().items():
        item = next((p for p in PRODUCTS if p["id"] == int(product_id)), None)
        if item:
            line_total = item["price"] * quantity
            total += line_total
            cart_items.append({"product": item, "quantity": quantity, "line_total": line_total})
    return render_template("cart.html", cart_items=cart_items, total=total)

@app.post("/remove/<int:product_id>")
def remove(product_id):
    cart = get_cart()
    cart.pop(str(product_id), None)
    session["cart"] = cart
    return redirect(url_for("cart"))

@app.post("/checkout")
def checkout():
    # پرداخت واقعی عمداً فعال نیست؛ برای آن باید درگاه معتبر و الزامات قانونی بررسی شود.
    if not get_cart():
        flash("سبد خرید خالی است.")
        return redirect(url_for("cart"))
    return render_template("checkout.html")

if __name__ == "__main__":
    app.run(debug=True)
