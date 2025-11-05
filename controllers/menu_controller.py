from flask import jsonify, request
from config.database import get_db
from models.menu_models import Menu
from sqlalchemy.orm import Session
from datetime import datetime

def get_all_menu():
    db: Session = next(get_db())
    data = db.query(Menu).all()
    return jsonify([{
        "id_menu": k.id_menu,
        "nama_menu": k.nama_menu,
        "price": k.price,
        "category": k.category,
        "image_url": k.image_url,
        "deskripsi": k.deskripsi,
    } for k in data])

def add_menu():  
    db: Session = next(get_db())
    body = request.json

    new_data = Menu(
        nama_menu=body["nama_menu"],
        price=body["price"],
        category=body["category"],
        image_url=body["image_url"],
        deskripsi=body["deskripsi"],
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "data": {
            "id_menu": new_data.id_menu,
            "nama_menu": new_data.nama_menu,
            "price": new_data.price,
            "category": new_data.category,
            "image_url": new_data.image_url,
            "deskripsi": new_data.deskripsi,
        }
    }), 201

def update_menu(id_menu):
    db: Session = next(get_db())
    body = request.json

    menu = db.query(Menu).filter(Menu.id_menu == id_menu).first()
    if not menu:
        return jsonify({"message": "menu tidak ditemukan"}), 404

    # Update field sesuai data yang dikirim
    menu.nama_menu = body.get("nama_menu", menu.nama_menu)
    menu.price = body.get("price", menu.price)
    menu.category = body.get("category", menu.category)
    menu.image_url = body.get("image_url", menu.image_url)
    menu.deskripsi = body.get("deskripsi", menu.deskripsi)
    db.commit()
    db.refresh(menu)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "data": {
            "id_menu": menu.id_menu,
            "nama_menu": menu.nama_menu,
            "price": menu.price,
            "category": menu.category,
            "image_url": menu.image_url,
            "deskripsi": menu.deskripsi,
        }
    }), 200


# =========================
# DELETE DATA MENU
# =========================
def delete_menu(id_menu):
    db: Session = next(get_db())
    menu = db.query(Menu).filter(Menu.id_menu == id_menu).first()
    if not menu:
        return jsonify({"message": "menu tidak ditemukan"}), 404

    db.delete(menu)
    db.commit()

    return jsonify({"message": f"Data menu dengan id {id_menu} berhasil dihapus"}), 200
