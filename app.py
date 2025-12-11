from flask import Flask, request, jsonify
from models import db, User, Car, Purchase
import config

app = Flask(__name__)
app.config.from_object(config)
db.init_app(app)

with app.app_context():
    db.create_all()

@app.route("/users", methods=["POST"])
def add_user():
    data = request.get_json()
    user = User(name=data["name"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify({"message": "User added"})

@app.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    return jsonify([{"id": u.id, "name": u.name, "email": u.email} for u in users])

@app.route("/cars", methods=["POST"])
def add_car():
    data = request.get_json()
    car = Car(brand=data["brand"], model=data["model"], price=data["price"])
    db.session.add(car)
    db.session.commit()
    return jsonify({"message": "Car added"})

@app.route("/cars", methods=["GET"])
def get_cars():
    cars = Car.query.all()
    return jsonify([{"id": c.id, "brand": c.brand, "model": c.model, "price": c.price} for c in cars])

@app.route("/purchases", methods=["POST"])
def add_purchase():
    data = request.get_json()
    purchase = Purchase(user_id=data["user_id"], car_id=data["car_id"])
    db.session.add(purchase)
    db.session.commit()
    return jsonify({"message": "Purchase added"})

@app.route("/purchases", methods=["GET"])
def get_purchases():
    purchases = Purchase.query.all()
    return jsonify([{"id": p.id, "user_id": p.user_id, "car_id": p.car_id} for p in purchases])

@app.route("/cars/<int:car_id>", methods=["GET"])
def get_car(car_id):
    car = Car.query.get(car_id)
    if not car:
        return jsonify({"error": "Car not found"}), 404
    return jsonify({
        "id": car.id,
        "brand": car.brand,
        "model": car.model,
        "price": car.price
    })


@app.route("/users/<int:user_id>", methods=["GET"])
def get_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404
    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email
    })


@app.route("/purchases/<int:purchase_id>", methods=["GET"])
def get_purchase(purchase_id):
    purchase = Purchase.query.get(purchase_id)
    if not purchase:
        return jsonify({"error": "Purchase not found"}), 404
    return jsonify({
        "id": purchase.id,
        "user_id": purchase.user_id,
        "car_id": purchase.car_id
    })
@app.route("/users/<int:user_id>", methods=["PUT"])
def update_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    data = request.get_json()

    user.name = data.get("name", user.name)
    user.email = data.get("email", user.email)

    db.session.commit()

    return jsonify({
        "id": user.id,
        "name": user.name,
        "email": user.email
    })

@app.route("/users/<int:user_id>", methods=["DELETE"])
def delete_user(user_id):
    user = User.query.get(user_id)
    if not user:
        return jsonify({"error": "User not found"}), 404

    db.session.delete(user)
    db.session.commit()

    return jsonify({"message": "User deleted"})

@app.route("/cars/<int:car_id>", methods=["PUT"])
def update_car(car_id):
    car = Car.query.get(car_id)
    if not car:
        return jsonify({"error": "Car not found"}), 404

    data = request.get_json()

    car.brand = data.get("brand", car.brand)
    car.model = data.get("model", car.model)
    car.price = data.get("price", car.price)

    db.session.commit()

    return jsonify({
        "id": car.id,
        "brand": car.brand,
        "model": car.model,
        "price": car.price
    })

@app.route("/cars/<int:car_id>", methods=["DELETE"])
def delete_car(car_id):
    car = Car.query.get(car_id)
    if not car:
        return jsonify({"error": "Car not found"}), 404

    db.session.delete(car)
    db.session.commit()

    return jsonify({"message": "Car deleted"})

@app.route("/purchases/<int:purchase_id>", methods=["PUT"])
def update_purchase(purchase_id):
    purchase = Purchase.query.get(purchase_id)
    if not purchase:
        return jsonify({"error": "Purchase not found"}), 404

    data = request.get_json()

    purchase.user_id = data.get("user_id", purchase.user_id)
    purchase.car_id = data.get("car_id", purchase.car_id)

    db.session.commit()

    return jsonify({
        "id": purchase.id,
        "user_id": purchase.user_id,
        "car_id": purchase.car_id
    })

@app.route("/purchases/<int:purchase_id>", methods=["DELETE"])
def delete_purchase(purchase_id):
    purchase = Purchase.query.get(purchase_id)
    if not purchase:
        return jsonify({"error": "Purchase not found"}), 404

    db.session.delete(purchase)
    db.session.commit()

    return jsonify({"message": "Purchase deleted"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
