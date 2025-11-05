from sqlalchemy import text
from config.database import engine  # pastikan file kamu bernama database.py seperti kode di atas

# Contoh: ubah nama kolom 'old_name' jadi 'new_name' di tabel 'nama_tabel'
category = "category"
id_category = "id_category"
menus = "menus"

# Buat query ALTER TABLE
alter_query = text(f"""
ALTER TABLE {menus}
RENAME COLUMN {category} TO {id_category};
""")

# Eksekusi query
with engine.connect() as connection:
    try:
        connection.execute(alter_query)
        connection.commit()
        print(f"Kolom '{category}' berhasil diubah menjadi '{id_category}' pada tabel '{menus}'")
    except Exception as e:
        print("Terjadi error:", e)
