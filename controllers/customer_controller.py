from flask import jsonify, request
from config.database import get_db
from models.customer_models import Customer
from sqlalchemy.orm import Session

def get_all_customer():
    db: Session = next(get_db())
    data = db.query(Customer).all()
    return jsonify([{
        "id_customer": c.id_customer,
        "nama_customer": c.nama_customer,
        "no_telp": c.no_telp,
        "alamat": c.alamat,
    } for c in data])

def add_customer():  
    db: Session = next(get_db())
    body = request.json

    new_data = Customer(
        nama_customer=body["nama_customer"],
        no_telp=body.get("no_telp"),
        alamat=body.get("alamat"),
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "data": {
            "id_customer": new_data.id_customer,
            "nama_customer": new_data.nama_customer,
            "no_telp": new_data.no_telp,
            "alamat": new_data.alamat,
        }
    }), 201

def update_customer(id_customer):
    db: Session = next(get_db())
    body = request.json

    customer = db.query(Customer).filter(Customer.id_customer == id_customer).first()
    if not customer:
        return jsonify({"message": "customer tidak ditemukan"}), 404

    customer.nama_customer = body.get("nama_customer", customer.nama_customer)
    customer.no_telp = body.get("no_telp", customer.no_telp)
    customer.alamat = body.get("alamat", customer.alamat)

    db.commit()
    db.refresh(customer)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "data": {
            "id_customer": customer.id_customer,
            "nama_customer": customer.nama_customer,
            "no_telp": customer.no_telp,
            "alamat": customer.alamat,
        }
    }), 200


def delete_customer(id_customer):
    db: Session = next(get_db())
    customer = db.query(Customer).filter(Customer.id_customer == id_customer).first()
    if not customer:
        return jsonify({"message": "customer tidak ditemukan"}), 404

    db.delete(customer)
    db.commit()

    return jsonify({"message": f"Data customer dengan id {id_customer} berhasil dihapus"}), 200


