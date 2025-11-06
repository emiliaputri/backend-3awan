from flask import jsonify, request
from config.database import get_db
from models.detail_order_models import DetailOrder
from sqlalchemy.orm import Session
from datetime import datetime

def get_all_detail_order():
    db: Session = next(get_db())
    data = db.query(DetailOrder).all()
    return jsonify([{
        "id_detail_order": k.id_detail_order,
        "id_order": k.id_order,
        "id_menus": k.id_menus,
        "jumlah_order": k.jumlah_order,
        "subtotal": k.subtotal,
    } for k in data])

def add_detail_order():  
    db: Session = next(get_db())
    body = request.json

    new_data = DetailOrder(
        id_order=body["id_order"],
        id_menus=body["id_menus"],
        jumlah_order=body["jumlah_order"],
        subtotal=body["subtotal"],
    )
    db.add(new_data)
    db.commit()
    db.refresh(new_data)

    return jsonify({
        "message": "Data berhasil ditambahkan",
        "data": {
            "id_detail_order": new_data.id_detail_order,
            "id_order": new_data.id_order,
            "id_menus": new_data.id_menus,
            "jumlah_order": new_data.jumlah_order,
            "subtotal": new_data.subtotal,
        }
    }), 201

def update_detail_order(id_detail_order):
    db: Session = next(get_db())
    body = request.json

    detail_order = db.query(DetailOrder).filter(DetailOrder.id_detail_order == id_detail_order).first()
    if not detail_order:
        return jsonify({"message": "detail order tidak ditemukan"}), 404

    # Update field sesuai data yang dikirim
    detail_order.id_order = body.get("id_order", detail_order.id_order)
    detail_order.id_menus = body.get("id_menus", detail_order.id_menus)
    detail_order.jumlah_order = body.get("jumlah_order", detail_order.jumlah_order)
    detail_order.subtotal = body.get("subtotal", detail_order.subtotal)

    db.commit()
    db.refresh(detail_order)

    return jsonify({
        "message": "Data berhasil diperbarui",
        "data": {
            "id_detail_order": detail_order.id_detail_order,
            "id_order": detail_order.id_order,
            "id_menus": detail_order.id_menus,
            "jumlah_order": detail_order.jumlah_order,
            "subtotal": detail_order.subtotal,
        }
    }), 200


# =========================
# DELETE DATA WISATA
# =========================
def delete_detail_order(id_detail_order):
    db: Session = next(get_db())
    detail_order = db.query(DetailOrder).filter(DetailOrder.id_detail_order == id_detail_order).first()
    if not detail_order:
        return jsonify({"message": "detail order tidak ditemukan"}), 404

    db.delete(detail_order)
    db.commit()

    return jsonify({"message": f"Data detail order dengan id {id_detail_order} berhasil dihapus"}), 200
def get_detail_order_by_menu_id(id_menu):
    db: Session = next(get_db())

    # inner join Menu <-> Kategori on id_kategori
    q = db.query(Menu, Kategori).join(Kategori, Menu.id_kategori == Kategori.id_kategori).filter(Menu.id_kategori == id_kategori)
    results = q.all()

    # results is list of tuples (Menu, Kategori)
    return jsonify([{
        "id_menu": m.id_menu,
        "nama_makanan": m.nama_makanan,
        "id_kategori": m.id_kategori,
        "kategori": k.kategori,
        "harga": m.harga,
        "deskripsi": m.deskripsi,
        "image_url": m.image_url
    } for (m, k) in results])