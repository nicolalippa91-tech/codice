import os

class Config:
    USER = "MarsicaAdmin"
    PASSWORD = "AdminNik91"
    DB_URI = f"mysql+pymysql://{USER}:{PASSWORD}@127.0.0.1:3306/marsica_bank"
    SECRET_KEY = os.getenv("APP_SECRET_KEY", "dev-key")  
    WEBHOOK_SECRET = os.getenv("WEBHOOK_SECRET", "MarsicaBankSecurity")
    ENV = os.getenv("FLASK_ENV", "development")
    DEBUG = ENV != "production"
