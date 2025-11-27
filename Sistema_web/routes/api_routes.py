# routes/api_routes.py
import os
from flask import Blueprint, request, jsonify
from base64 import b64encode
import uuid
from datetime import datetime
import config
import globals as g
from utils import _limpiar_colas_antiguas, _crear_registro_vehiculo

# ¡NO importamos db_connector!

api_bp = Blueprint('api', __name__, url_prefix='/api')

def _buscar_vehiculo_por_placa(placa):
    if not placa:
        return None
    for track_id, vehiculo in g.DB_VEHICULOS.items():
        if vehiculo["placa_texto"] == placa:
            return track_id
    return None

@api_bp.route('/guardar-foto-placa', methods=['POST'])
def handle_guardar_foto_placa():
    if 'crop_image' not in request.files:
        return jsonify({"error": "No se encontró el archivo 'crop_image'"}), 400
    img_file = request.files['crop_image']
    placa_inferida = request.form.get('placa_inferida', None) 
    
    track_id_existente = _buscar_vehiculo_por_placa(placa_inferida)
    
    if (track_id_existente and 
        track_id_existente in g.DB_VEHICULOS and
        g.DB_VEHICULOS[track_id_existente]["status"] == "en_salida"):
        
        g.DB_VEHICULOS[track_id_existente]["status"] = "listo_para_pagar"
        print(f"🚗 LISTO PARA PAGAR: Auto {track_id_existente} ({placa_inferida}) detectado en salida.")
        return jsonify({"mensaje": f"Auto listo para pagar."}), 200
    
    filename = f"crop_{uuid.uuid4().hex[:8]}.jpg"
    filepath = os.path.join(config.UPLOAD_FOLDER, filename)
    img_file.save(filepath)
    id_asociado = None
    ahora = datetime.now()
    
    with g.cola_lock:
        _limpiar_colas_antiguas(g.COLA_DE_IDS_PENDIENTES)
        if g.COLA_DE_IDS_PENDIENTES:
            id_asociado, _ = g.COLA_DE_IDS_PENDIENTES.popleft()
        else:
            g.COLA_DE_FOTOS_PENDIENTES.append((filename, ahora, placa_inferida)) 
            
    if id_asociado:
        _crear_registro_vehiculo(id_asociado, filename, placa_inferida)
        
    return jsonify({"mensaje": f"Foto recibida. Placa: {placa_inferida if placa_inferida else 'N/A'}"}), 201

# ===================================================================
# ¡¡FUNCIÓN CORREGIDA (CON EL PARCHE ANTI-RECICLAJE)!!
# ===================================================================
@api_bp.route('/cenital/reportar-nuevo-id', methods=['POST'])
def handle_reportar_nuevo_id():
    data = request.json
    track_id = data.get('id')
    if not track_id:
        return jsonify({"error": "Falta el 'id'"}), 400
        
    # ==================================
    # ¡¡AQUÍ ESTÁ EL ARREGLO QUE PEDISTE!!
    # Si el ID ya está en nuestra DB de RAM, lo ignoramos.
    # ¡Esto evita que un auto nuevo SOBREESCRIBA a uno viejo!
    if track_id in g.DB_VEHICULOS:
        print(f"♻️ ID Reciclado Ignorado: {track_id} ya existe. No se sobrescribirá.")
        return jsonify({"mensaje": "ID ya existe, ignorado"}), 202 # 202 Accepted
    # ==================================

    # Si es un ID genuinamente nuevo, continuar...
    foto_asociada = None
    placa_de_foto_asociada = None
    ahora = datetime.now()
    
    with g.cola_lock:
        _limpiar_colas_antiguas(g.COLA_DE_FOTOS_PENDIENTES)
        if g.COLA_DE_FOTOS_PENDIENTES:
            foto_asociada, _, placa_de_foto_asociada = g.COLA_DE_FOTOS_PENDIENTES.popleft() 
        else:
            g.COLA_DE_IDS_PENDIENTES.append((track_id, ahora))
            
    if foto_asociada:
        _crear_registro_vehiculo(track_id, foto_asociada, placa_de_foto_asociada)
        
    return jsonify({"mensaje": f"ID {track_id} reportado"}), 201
# ===================================================================


@api_bp.route('/cenital/reportar-salida', methods=['POST'])
def handle_reportar_salida():
    data = request.json
    track_id = data.get('id')
    if not track_id:
        return jsonify({"error": "Falta el 'id'"}), 400
    if track_id in g.DB_VEHICULOS:
        if g.DB_VEHICULOS[track_id]["status"] == "estacionado":
            g.DB_VEHICULOS[track_id]["status"] = "en_salida"
            print(f"➡️  AUTO EN TRÁNSITO: {track_id} ha salido del spot. Esperando en la salida.")
            return jsonify({"mensaje": "Auto marcado como 'en_salida'"})
        else:
            return jsonify({"mensaje": "Auto ya estaba en proceso de salida"}), 202
    else:
        return jsonify({"error": "ID de vehículo no encontrado"}), 404

@api_bp.route('/cenital/actualizar-vista', methods=['POST'])
def handle_actualizar_vista():
    if 'vista_image' not in request.files:
        return jsonify({"error": "No se encontró el archivo 'vista_image'"}), 400
    img_file = request.files['vista_image']
    filename = "vista_cenital.jpg"
    filepath = os.path.join('static', filename)
    try:
        img_file.save(filepath)
        return jsonify({"mensaje": "Vista actualizada"}), 201
    except Exception as e:
        print(f"🚨 Error al guardar vista_cenital.jpg: {e}")
        return jsonify({"error": "No se pudo guardar la imagen"}), 500

@api_bp.route('/fotos-para-revision', methods=['GET'])
def get_fotos_para_revision():
    """ Devuelve solo los vehículos que están PENDIENTES o ESTACIONADOS. """
    tareas = []
    for vehiculo in g.DB_VEHICULOS.values():
        if vehiculo["status"] == "pendiente" or vehiculo["status"] == "estacionado":
            tareas.append(vehiculo)
    tareas.sort(key=lambda x: x['hora_entrada'])
    return jsonify(tareas)

@api_bp.route('/vehiculos-para-pagar', methods=['GET'])
def get_vehiculos_para_pagar():
    """ Devuelve solo los vehículos que están LISTOS PARA PAGAR. """
    tareas = []
    for vehiculo in g.DB_VEHICULOS.values():
        if vehiculo["status"] == "listo_para_pagar":
            tareas.append(vehiculo)
    tareas.sort(key=lambda x: x['hora_entrada'])
    return jsonify(tareas)

@api_bp.route('/fotos/asignar-placa', methods=['POST'])
def handle_asignar_placa():
    data = request.json
    id_vehiculo = data.get('id_vehiculo')
    placa_texto = data.get('placa_texto')
    if not id_vehiculo or not placa_texto:
        return jsonify({"error": "Faltan 'id_vehiculo' o 'placa_texto'"}), 400
    if id_vehiculo in g.DB_VEHICULOS:
        placa_limpia = placa_texto.upper().strip()
        g.DB_VEHICULOS[id_vehiculo]['placa_texto'] = placa_limpia
        if g.DB_VEHICULOS[id_vehiculo]["status"] == "pendiente":
             g.DB_VEHICULOS[id_vehiculo]["status"] = "estacionado"
        print(f"✅ PLACA ASIGNADA/EDITADA (HUMANO): ID {id_vehiculo} -> {placa_limpia}")
        return jsonify({"mensaje": "Placa asignada correctamente"})
    else:
        return jsonify({"error": "ID de vehículo no encontrado"}), 404

@api_bp.route('/cenital/obtener-placas', methods=['GET'])
def get_placas_asignadas():
    placas_asignadas = {}
    for track_id, vehiculo in g.DB_VEHICULOS.items():
        if vehiculo["placa_texto"] != "PENDIENTE":
            placas_asignadas[track_id] = vehiculo["placa_texto"]
    return jsonify(placas_asignadas)

@api_bp.route('/simular-pago', methods=['POST'])
def handle_simular_pago():
    # (¡Versión simple, SOLO RAM!)
    data = request.json
    id_vehiculo = data.get('id_vehiculo') # Este es el track_id
    
    if not id_vehiculo:
        return jsonify({"error": "Falta el 'id_vehiculo'"}), 400
        
    if id_vehiculo in g.DB_VEHICULOS:
        
        # 1. Obtener datos de la RAM
        vehiculo_saliente = g.DB_VEHICULOS.pop(id_vehiculo) # ¡Lo borramos de la RAM!
        
        placa_texto = vehiculo_saliente['placa_texto']
        hora_entrada_str = vehiculo_saliente['hora_entrada']
        hora_entrada = datetime.fromisoformat(hora_entrada_str)
        hora_pago = datetime.now()
        
        # 2. Calcular tiempo y costo (¡Simple!)
        tiempo_total = hora_pago - hora_entrada
        total_segundos = max(1, int(tiempo_total.total_seconds()))
        total_minutos = (total_segundos + 59) // 60 
        
        # Lógica de Tarifa Demo (1 Bs. c/5 seg)
        bloques_de_5_segundos = (total_segundos + 4) // 5 
        costo_total = bloques_de_5_segundos * 1.00 
        costo_total = round(costo_total, 2)
        
        # 3. Guardar en el Reporte de RAM
        reporte_simple = {
            "placa_texto": placa_texto,
            "hora_entrada": hora_entrada,
            "hora_pago": hora_pago,
            "tiempo_total_minutos": total_minutos,
            "costo_total": costo_total
        }
        g.REPORTE_DE_PAGOS.append(reporte_simple)
            
        print(f"💸 PAGO SIMULADO: Auto {id_vehiculo} ({placa_texto}). Costo: {costo_total} Bs.")
        print(f"📊 Reporte de sesión actualizado. Total de pagos: {len(g.REPORTE_DE_PAGOS)}")
        return jsonify({"mensaje": "Pago simulado exitoso. Auto eliminado."})
            
    else:
        print(f"💸 PAGO SIMULADO FALLIDO: Auto {id_vehiculo} no encontrado en RAM.")
        return jsonify({"error": "ID de vehículo no encontrado"}), 404