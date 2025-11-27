# routes/admin_routes.py
import socket
import io
import qrcode
import jwt
from flask import Blueprint, request, render_template, current_app
from datetime import datetime, timedelta, timezone
from base64 import b64encode
import config
import globals as g 


admin_bp = Blueprint('admin', __name__, url_prefix='/admin')

@admin_bp.route('/')
def admin_reportes():
    """ Muestra la página principal de reportes (AHORA CON DATOS DE RAM) """
    try:

        registros_pagados = g.REPORTE_DE_PAGOS
        
        # Calcular totales
        total_dinero_hoy = sum(r['costo_total'] for r in registros_pagados if r['costo_total'])
        total_autos_hoy = len(registros_pagados)
        
        return render_template('admin/reportes.html',
                               reporte_hoy=registros_pagados,
                               total_dinero_hoy=total_dinero_hoy,
                               total_autos_hoy=total_autos_hoy) 
    except Exception as e:
        print(f"🚨 ERROR FATAL: {e}")
        return "Error al generar el reporte.", 500

@admin_bp.route('/generar-qr')
def admin_generar_qr_form():
    
    try:
        return render_template('admin/generar_qr.html')
    except Exception as e:
        print(f"🚨 ERROR FATAL: {e}")
        return "Error: No se encontró 'admin/generar_qr.html'.", 404

@admin_bp.route('/procesar-qr', methods=['POST'])
def admin_procesar_qr():
    try:
        duracion_horas = int(request.form.get('duracion_horas', 5))
        duracion_minutos = duracion_horas * 60

        payload = {
            'sub': 'usuario_invitado',
            'iat': datetime.now(timezone.utc),
            'exp': datetime.now(timezone.utc) + timedelta(minutes=duracion_minutos)
        }
        token = jwt.encode(payload, config.SECRET_KEY, algorithm="HS256")
        
        try:
    
            
        
            s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
            s.connect(("8.8.8.8", 80))
            mi_ip_dinamica = s.getsockname()[0]
            s.close()
        except Exception:
            # Si falla (no hay red), usamos localhost
            mi_ip_dinamica = "127.0.0.1"

        print(f"📡 IP DETECTADA PARA EL QR: {mi_ip_dinamica}") 
        
        # Aquí se inserta la IP detectada automáticamente
        base_url = "https://jerri-savorless-rightwardly.ngrok-free.dev/" 
        # ==========================================================
        
        url_acceso = f"{base_url}?token={token}"
        qr_img = qrcode.make(url_acceso)
        
        buf = io.BytesIO()
        qr_img.save(buf, format='PNG')
        byte_data = buf.getvalue()
        qr_data_uri = "data:image/png;base64," + (b64encode(byte_data).decode('utf-8'))
        
        return render_template('admin/mostrar_qr.html', 
                               qr_data_uri=qr_data_uri,
                               url_acceso=url_acceso,
                               duracion_horas=duracion_horas)
                               
    except Exception as e:
        print(f"🚨 ERROR generando QR: {e}")
        return "Error al generar el QR.", 500