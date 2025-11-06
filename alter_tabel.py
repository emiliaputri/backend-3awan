from sqlalchemy import text
from config.database import engine

# Deteksi jenis database dari engine yang sudah dikonfigurasi
db_dialect = engine.dialect.name
is_postgresql = db_dialect == "postgresql"

# Tambahkan field subtotal ke tabel detail_order
table_name = "detail_order"
new_column = "subtotal"

if is_postgresql:
    # PostgreSQL syntax
    alter_query = text(f"""
    ALTER TABLE {table_name}
    ADD COLUMN IF NOT EXISTS {new_column} INTEGER;
    """)
else:
    # SQLite syntax
    alter_query = text(f"""
    ALTER TABLE {table_name}
    ADD COLUMN {new_column} INTEGER;
    """)

# Eksekusi query
with engine.connect() as connection:
    try:
        connection.execute(alter_query)
        connection.commit()
        print(f"Kolom '{new_column}' berhasil ditambahkan ke tabel '{table_name}'")
    except Exception as e:
        print("Terjadi error:", e)