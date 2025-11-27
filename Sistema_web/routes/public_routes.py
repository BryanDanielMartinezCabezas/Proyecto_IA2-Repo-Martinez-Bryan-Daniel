# routes/public_routes.py
import jwt
from flask import Blueprint, request, render_template, current_app, send_from_directory
import config
import globals as g
# (¡Sin db_connector!)

public_bp = Blueprint('public', __name__)

@public_bp.route('/')
def servir_index_html():
    """ Sirve la Zona de Corrección (Acepta AMBOS tokens) """
    token = request.args.get('token')
    
    if not token:
        return render_template('acceso_denegado.html'), 401

    # ==================================
    # ¡LÓGICA DE DOBLE TOKEN (CORREGIDA)!
    # ==================================
    if token == config.MASTER_TOKEN:
        # 1. Si es el Token Maestro, pasa
        return render_template('index.html')
    
    try:
        # 2. Si no, intenta verificarlo como JWT
        jwt.decode(token, config.SECRET_KEY, algorithms=["HS256"])
        return render_template('index.html')
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        # 3. Si falla AMBOS, denegado
        print("Acceso denegado: Token temporal inválido o expirado.")
        return render_template('acceso_denegado.html'), 401

@public_bp.route('/pagos')
def servir_pagos_html():
    """ Sirve la Zona de Pagos (Acepta AMBOS tokens) """
    token = request.args.get('token')
    
    if not token:
        return render_template('acceso_denegado.html'), 401

    # ==================================
    # ¡LÓGICA DE DOBLE TOKEN (CORREGIDA)!
    # ==================================
    if token == config.MASTER_TOKEN:
        return render_template('pagos.html')

    try:
        jwt.decode(token, config.SECRET_KEY, algorithms=["HS256"])
        return render_template('pagos.html')
    except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
        print("Acceso denegado: Token temporal inválido o expirado.")
        return render_template('acceso_denegado.html'), 401

@public_bp.route('/dashboard')
def servir_dashboard_publico():
    """ Sirve el Dashboard Público (Acepta AMBOS tokens) """
    token = request.args.get('token')
    
    if not token:
        return render_template('acceso_denegado.html'), 401

    # ==================================
    # ¡LÓGICA DE DOBLE TOKEN (CORREGIDA)!
    # ==================================
    valid = False
    if token == config.MASTER_TOKEN:
        valid = True
    else:
        try:
            jwt.decode(token, config.SECRET_KEY, algorithms=["HS256"])
            valid = True
        except (jwt.ExpiredSignatureError, jwt.InvalidTokenError):
             print("Acceso denegado: Token temporal inválido o expirado.")
             return render_template('acceso_denegado.html'), 401

    # ¡Calculamos desde la RAM (globals.py)!
    if valid:
        cantidad_autos = len(g.DB_VEHICULOS)
        espacio_disponible = config.TOTAL_ESPACIOS - cantidad_autos
        
        return render_template('dashboard_publico.html',
                               cantidad_autos=cantidad_autos,
                               espacio_disponible=espacio_disponible,
                               total_espacios=config.TOTAL_ESPACIOS)
    
    # Si por alguna razón (que no debería pasar) no es válido
    return render_template('acceso_denegado.html'), 401


@public_bp.route('/uploads/<filename>')
def serve_upload(filename):
    return send_from_directory(config.UPLOAD_FOLDER, filename)