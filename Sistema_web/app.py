# app.py
import os
from flask import Flask
import config 

# 1. Importar los Blueprints 
from routes.api_routes import api_bp
from routes.admin_routes import admin_bp
from routes.public_routes import public_bp

# 2. Crear la aplicación
app = Flask(__name__)

# 3. Cargar la configuración
app.config['UPLOAD_FOLDER'] = config.UPLOAD_FOLDER
app.config['SECRET_KEY'] = config.SECRET_KEY

# 4. Registrar los Blueprints 
app.register_blueprint(api_bp)
app.register_blueprint(admin_bp)
app.register_blueprint(public_bp)

# 5. Iniciar la aplicación
if __name__ == '__main__':
    # Asegurarse de que las carpetas existan
    os.makedirs(config.UPLOAD_FOLDER, exist_ok=True)
    os.makedirs(os.path.join('templates', 'admin'), exist_ok=True)
    
    print("Iniciando servidor Flask...")
    print(f"==> http://localhost:5000")
    print("Blueprints registrados:")
    print("  - api_bp (en /api)")
    print("  - admin_bp (en /admin)")
    print("  - public_bp (en /)")
    
    app.run(debug=True, threaded=True, host='0.0.0.0', port=5000)