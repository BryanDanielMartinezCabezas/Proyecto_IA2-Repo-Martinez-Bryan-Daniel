# utils.py
from datetime import datetime
import globals as g 
import config


def _limpiar_colas_antiguas(cola):

    ahora = datetime.now()
    while cola:
        timestamp = cola[0][1] 
        if (ahora - timestamp).total_seconds() > config.MAX_QUEUE_WAIT_SECONDS:
            item_descartado = cola.popleft()
            print(f"🧹 LIMPIEZA: Item '{item_descartado[0]}' era muy viejo y fue descartado.")
        else:
            break

def _crear_registro_vehiculo(track_id, foto_filename, placa_inferida=None):

    texto_final_placa = placa_inferida if placa_inferida else "PENDIENTE"
    status_inicial = "estacionado" if placa_inferida else "pendiente"
    hora_entrada = datetime.now()

    if track_id in g.DB_VEHICULOS:
        print(f"⚠️ ADVERTENCIA: ID {track_id} ya existía. Sobrescribiendo en RAM.")
    
    g.DB_VEHICULOS[track_id] = {
        "id": track_id,
        "foto": foto_filename,
        "placa_texto": texto_final_placa,
        "hora_entrada": hora_entrada.isoformat(),
        "status": status_inicial
    }
    print(f"✅ RAM CREADA: ID {track_id} <-> Placa: {texto_final_placa} | Status: {status_inicial}")
    
