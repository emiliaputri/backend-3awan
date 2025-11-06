from flask import jsonify, request
from config.database import get_db
from models.order_models import Order
from sqlalchemy.orm import Session
from datetime import datetime

def get_all_order():
    db: Session = next(get_db())
    data = db.query(Order).all()
    return jsonify([{
        "id_order": k.id_order,
        "id_customer": k.id_customer,
        "tanggal_order": k.tanggal_order,
        "status_order": k.status_order,
    } for k in data])

def add_order():  
    db: Session = next(get_db())
    body = request.json

    new_data = Order(
        id_customer=body["id_customer"],
        tanggal_order=body["tanggal_order"],
        status_order=body["status_order"],
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "data": {
            "id_order": new_data.id_order,
            "id_customer": new_data.id_customer,
            "tanggal_order": new_data.tanggal_order,
            "status_order": new_data.status_order,
        }
    }), 201

def update_order(id_order):
    db: Session = next(get_db())
    body = request.json

    order = db.query(Order).filter(Order.id_order == id_order).first()
    if not order:
        return jsonify({"message": "menu tidak ditemukan"}), 404

    # Update field sesuai data yang dikirim
    order.id_customer = body.get("id_customer", order.id_customer)
    order.tanggal_order = body.get("tanggal_order", order.tanggal_order)
    order.status_order = body.get("status_order", order.status_order)

    db.commit()
    db.refresh(order)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "data": {
            "id_order": order.id_order,
            "id_customer": order.id_customer,
            "tanggal_order": order.tanggal_order,
            "status_order": order.status_order,
        }
    }), 200


# =========================
# DELETE DATA ORDER
# =========================
def delete_order(id_order):
    db: Session = next(get_db())
    order = db.query(Order).filter(Order.id_order == id_order).first()
    if not order:
        return jsonify({"message": "order tidak ditemukan"}), 404

    db.delete(order)
    db.commit()

    return jsonify({"message": f"Data order dengan id {id_order} berhasil dihapus"}), 200