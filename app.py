from flask import Flask
import logging
import os  # untuk ambil PORT dari Railway
from flask_cors import CORS # Import CORS

from config.database import engine, Base
import models.menu_models  # register model(s)
from routes.web import web

app = Flask(__name__)


# Daftarkan blueprint routes
app.register_blueprint(web)
CORS(app)

def create_tables_safely():
    """Try to create DB tables but handle connection errors gracefully.

    This is only called when running the app directly (local dev). For
    production (Gunicorn / Railway) migrations or managed schema deployment
    should be used instead.
    """
    try:
        Base.metadata.create_all(bind=engine)
        logging.info("Database tables created/verified successfully.")
    except Exception as e:
        # Don't crash the whole app if remote DB is temporarily unreachable.
        logging.exception("Could not create/verify database tables: %s", e)


if __name__ == "__main__":
    create_tables_safely()

    port = int(os.environ.get("PORT", 5000))
    # Enable Flask debug locally only when explicitly requested
    debug = bool(os.environ.get("FLASK_DEBUG", False))
    app.run(debug=debug, host="0.0.0.0", port=port)
