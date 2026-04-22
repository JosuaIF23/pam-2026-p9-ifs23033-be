from flask import Flask
from flask_cors import CORS
from app.extensions import Base, engine

# 🔥 Ubah motivation_bp menjadi recommendation_bp di sini
from app.routes.recommendation_routes import recommendation_bp

def create_app():
    app = Flask(__name__)
    
    # enable cors
    CORS(app)

    # create tables
    Base.metadata.create_all(bind=engine)

    # 🔥 Daftarkan blueprint dengan nama yang baru
    app.register_blueprint(recommendation_bp)

    return app