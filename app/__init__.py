from flask import Flask
from flask_cors import CORS
from app.extensions import db, migrate
from app.config import Config

def create_app():
     # Membuat instance Flask dengan folder static & templates
    app = Flask(__name__, static_folder="static", template_folder="templates")

    # Mengaktifkan CORS agar Front-End (React) boleh mengakses API Flask
    CORS(app)  

    # Memuat konfigurasi dari file Config (database, secret_key, dll)
    app.config.from_object(Config)

    # Inisialisasi database dan migrasi
    db.init_app(app)
    migrate.init_app(app, db)

    # Register blueprint user routes 
    from app.routes.user_routes import user_bp
    app.register_blueprint(user_bp, url_prefix='/api/users')

    # Register blueprint untuk JSON/CSV/XLSX loader
    from app.routes.data_routes import data_bp
    app.register_blueprint(data_bp, url_prefix='/api')

    return app
