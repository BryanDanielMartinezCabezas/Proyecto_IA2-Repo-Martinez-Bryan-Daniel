# 🅿️ Parkeaton - Sistema de Parqueo 24 Horas con MySQL

Sistema completo de gestión de parqueadero desarrollado en Python con Flask, MySQL y una interfaz web interactiva con configuración editable de espacios.

## ✨ Características

- **Configuración Editable**: Cambia espacios totales y tarifa en tiempo real
- **Base de Datos MySQL**: Almacenamiento persistente y escalable
- **Gestión de Espacios**: Control dinámico de espacios disponibles y ocupados
- **Registro de Entrada/Salida**: Registro automático con timestamp
- **Cálculo de Tarifas**: Tarifa configurable por hora
- **Histórico de Movimientos**: Registros completos de todas las transacciones
- **Panel de Control**: Dashboard en tiempo real con estadísticas
- **Búsqueda de Vehículos**: Localiza vehículos por placa
- **API REST**: Endpoints completos para integración

## 📋 Requisitos

- Python 3.8+
- MySQL Server 5.7+
- pip (gestor de paquetes)

## 🚀 Instalación

### 1. Instalar MySQL Server

Descarga e instala MySQL desde: https://www.mysql.com/downloads/

### 2. Crear la base de datos

\`\`\`bash
mysql -u root -p
\`\`\`

Luego ejecuta en MySQL:

\`\`\`sql
CREATE DATABASE parking_system;
\`\`\`

### 3. Clonar o descargar el proyecto

\`\`\`bash
cd parkeaton
\`\`\`

### 4. Crear entorno virtual

\`\`\`bash
python -m venv venv

# En Windows:
venv\Scripts\activate
# En Linux/Mac:
source venv/bin/activate
\`\`\`

### 5. Instalar dependencias

\`\`\`bash
pip install -r requirements.txt
\`\`\`

### 6. Configurar variables de entorno

Edita el archivo `.env`:

\`\`\`env
DB_HOST=localhost
DB_USER=root
DB_PASSWORD=tu_contraseña
DB_NAME=parking_system
\`\`\`

### 7. Ejecutar la aplicación

\`\`\`bash
python app.py
\`\`\`

## 🌐 Acceso a la Aplicación

Una vez ejecutado, accede a:

\`\`\`
http://localhost:5000
\`\`\`

## 📚 Endpoints de la API

### Configuración del Parqueadero

**GET** `/api/config`
\`\`\`json
{
    "id": 1,
    "nombre_parqueo": "Parkeaton Principal",
    "espacios_totales": 50,
    "espacios_ocupados": 2,
    "espacios_disponibles": 48,
    "tarifa_por_hora": 15000,
    "fecha_hora": "10/11/2025, 10:30:45 AM"
}
\`\`\`

**PUT** `/api/config/update`
\`\`\`json
{
    "espacios_totales": 100,
    "tarifa_por_hora": 20000
}
\`\`\`

### Estado del Parqueadero

**GET** `/api/estado`
\`\`\`json
{
    "total_espacios": 50,
    "ocupados": 2,
    "disponibles": 48,
    "fecha_hora": "10/11/2025, 10:30:45 AM",
    "tarifa_horaria": 15000
}
\`\`\`

### Listar Vehículos

**GET** `/api/vehiculos`
\`\`\`json
[
    {
        "id": 1,
        "placa": "ABC123",
        "tipo": "Automóvil",
        "entrada": "2025-11-10T10:15:00",
        "tiempo": "2h 15m",
        "costo": "$33,750"
    }
]
\`\`\`

### Registrar Entrada

**POST** `/api/registrar-entrada`
\`\`\`json
{
    "placa": "ABC123",
    "tipo": "Automóvil"
}
\`\`\`

### Registrar Salida

**POST** `/api/registrar-salida`
\`\`\`json
{
    "placa": "ABC123"
}
\`\`\`

### Buscar Vehículo

**GET** `/api/buscar-placa/<placa>`

### Reportes

**GET** `/api/reportes`
\`\`\`json
{
    "resumen": {
        "total_salidas": 10,
        "ingreso_total": "$500,000",
        "tiempo_promedio": "120 minutos"
    },
    "ultimas_salidas": [...]
}
\`\`\`

## 💾 Base de Datos

Se crean automáticamente las siguientes tablas:

- **parking_config**: Configuración del parqueadero
- **vehiculos**: Vehículos estacionados actualmente
- **historico**: Registro histórico de todas las transacciones

## 🎨 Interfaz

- Dashboard con estadísticas en tiempo real
- Botón ⚙️ para editar configuración de espacios y tarifa
- Modal para registrar entrada
- Modal para buscar y registrar salida
- Grid de vehículos con información detallada
- Actualización automática cada 5 segundos
- Respuesta dinámica de espacios disponibles

## 💰 Tarifa Configurable

La tarifa es completamente editable desde la interfaz:
- Accede al botón ⚙️ en la tarjeta de configuración
- Cambia espacios totales y tarifa por hora
- Los cambios aplican inmediatamente

## 📝 Ejemplo de Uso

1. **Configurar Espacios**: 
   - Haz clic en ⚙️ en la tarjeta "Configuración de Espacios"
   - Establece el número de espacios totales
   - Configura la tarifa por hora
   - Guarda los cambios

2. **Registrar Entrada**: 
   - Clic en "Registrar Entrada"
   - Ingresar placa (ej: ABC123)
   - Seleccionar tipo de vehículo
   - Confirmar

3. **Registrar Salida**:
   - Clic en "Registrar Salida"
   - Ingresar placa del vehículo
   - Ver costo total (actualizado según tarifa configurada)
   - Confirmar salida

## 🔄 Actualización Automática

- Panel de estado: Se actualiza cada 5 segundos
- Fecha y hora: Se actualiza cada segundo
- Lista de vehículos: Se actualiza cada 5 segundos
- Espacios disponibles: Se recalculan automáticamente

## 🛠️ Estructura del Proyecto

\`\`\`
parkeaton/
├── app.py              # Aplicación principal Flask con MySQL
├── requirements.txt    # Dependencias Python
├── .env               # Configuración de base de datos
├── templates/
│   └── index.html     # Interfaz web interactiva
└── scripts/
    └── init_database.sql  # Script de inicialización DB (opcional)
\`\`\`

## 📱 Características Técnicas

- **Backend**: Flask 3.0.0 con CORS
- **BD**: MySQL con conectores seguros
- **Frontend**: HTML5, CSS3, JavaScript Vanilla
- **API**: RESTful con manejo de errores
- **Tiempo Real**: Updates automáticos sin necesidad de F5
- **Variables de Entorno**: Configuración segura con python-dotenv

## 🔐 Configuración de Seguridad

- Credenciales de BD en archivo `.env` (no en código)
- Validaciones en servidor (no confiar solo en cliente)
- Índices en BD para mejor rendimiento
- Foreign keys para integridad referencial

## ⚙️ Variables de Configuración

En `.env`:

\`\`\`env
DB_HOST=localhost              # Host de MySQL
DB_USER=root                   # Usuario de MySQL
DB_PASSWORD=                   # Contraseña (dejar vacío si no tiene)
DB_NAME=parking_system         # Nombre de la base de datos
\`\`\`

## 🐛 Solución de Problemas

**Error de conexión a MySQL**:
- Verifica que MySQL esté corriendo
- Confirma las credenciales en `.env`
- Asegúrate de que la base de datos existe: `CREATE DATABASE parking_system;`

**Puerto 5000 en uso**:
\`\`\`python
app.run(debug=True, host='0.0.0.0', port=8000)  # Cambiar a otro puerto en app.py
\`\`\`

**Error de CORS**:
- Ya está configurado `CORS(app)` en la aplicación
- Si persiste, verifica que Flask-CORS esté instalado

**Credenciales de MySQL incorrectas**:
- Verifica `.env` tenga las credenciales correctas
- Reinicia la aplicación para que cargue las variables

---

¡Sistema de parqueo totalmente funcional con MySQL y configuración editable! 🚗
