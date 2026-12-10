from flask import Flask
from config import Config
from routes.home import home_bp
from routes.auth import auth_bp
from routes.dashboard import dashboard_bp

app = Flask(__name__, template_folder='template')
app.config.from_object(Config)

app.register_blueprint(home_bp)
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)

if __name__ == '__main__':
    app.run(
        host=Config.APP_HOST,
        port=Config.APP_PORT,
        debug=Config.DEBUG
    )