# globals.py
from collections import deque
import threading

# 1. Las colas de asociación (FIFO)
COLA_DE_FOTOS_PENDIENTES = deque() 
COLA_DE_IDS_PENDIENTES = deque()

# 2. El Lock
cola_lock = threading.Lock()

# 3. Nuestra "Base de Datos" simulada (Autos Activos)
DB_VEHICULOS = {}


# Guardará un historial de los autos que SÍ pagaron
REPORTE_DE_PAGOS = []