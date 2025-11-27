# Sistema de Parqueo Inteligente - Parqueatón

Este repositorio contiene el código fuente, los notebooks de investigación y los recursos del sistema "Parqueatón". Este proyecto consiste en una solución integral para la gestión de estacionamientos, combinando una plataforma web de administración con módulos de inteligencia artificial para la detección de vehículos y reconocimiento automático de placas (LPR) mediante la arquitectura RT-DETR.

## Estructura del Proyecto

El proyecto se encuentra organizado en los siguientes directorios para separar la lógica de negocio de los componentes de investigación:

* **sistema_web**: Contiene el código fuente de la aplicación desarrollada en Python (Flask). Incluye el backend, las rutas de la API, plantillas HTML, archivos estáticos y la lógica de conexión a base de datos.
* **modelos_entrenados**: Directorio que aloja los archivos de pesos (.pt) de los modelos de visión artificial ya entrenados. Se incluyen los modelos específicos para la detección de vehículos y la lectura de caracteres.
* **colabs**: Contiene los archivos Jupyter Notebook (.ipynb) originales. Estos documentos registran el proceso de entrenamiento, las pruebas de inferencia y la validación de los algoritmos utilizados.

## Requisitos Previos

Para la correcta ejecución del sistema, se requiere:

* Python 3.8 o superior.
* Git Large File Storage (Git LFS) instalado y configurado (necesario para gestionar los archivos de modelos que superan los 100MB).
* Acceso a una cámara web (para las pruebas de inferencia en tiempo real).
* Cuenta de Google (si se opta por ejecutar los cuadernos en Google Colab).

## Instalación y Configuración

Siga los siguientes pasos para desplegar el entorno de desarrollo localmente:

1. Clonar el repositorio
   Es fundamental tener Git LFS inicializado para descargar correctamente los modelos pesados.

   git clone <URL_DEL_REPOSITORIO>

2. Configurar el entorno virtual
   Se recomienda aislar las dependencias del proyecto.

   python -m venv venv

   # En Windows:
   venv\Scripts\activate

   # En Linux/macOS:
   source venv/bin/activate

3. Instalar dependencias
   El archivo de requisitos ubicado en la raíz del proyecto contiene todas las librerías necesarias tanto para el sistema web como para los módulos de inteligencia artificial.

   pip install -r requirements.txt

## Ejecución del Sistema

### Aplicación Web
Para iniciar el servidor web y acceder al panel de administración:

cd sistema_web
python app.py

La aplicación se ejecutará por defecto en el puerto 5000 de localhost.

### Inferencia y Modelos (Google Colab)

Los cuadernos de trabajo ubicados en el directorio `colabs` están diseñados para documentar el proceso experimental. Se recomienda su ejecución utilizando **Google Colab** para aprovechar la aceleración por GPU.

**Nota Importante sobre Rutas de Archivos:**
Los notebooks originales contienen rutas absolutas referenciadas al entorno de Google Drive (ejemplo: `/content/drive/MyDrive/...`). Para ejecutar estos archivos correctamente, ya sea en local o en una nueva instancia de Colab, es obligatorio realizar la siguiente adaptación:

1. Localice la celda donde se definen las variables de carga del modelo (generalmente `model = YOLO(...)`).
2. Modifique la ruta del archivo `.pt` para que apunte a la ubicación correspondiente dentro de la carpeta `modelos_entrenados` de este repositorio.

Ejemplo de adaptación:
* **Ruta original:** `/content/drive/MyDrive/Tesis/weights/best.pt`
* **Ruta a modificar:** `./modelos_entrenados/rtdetr_l_placas_v2_sinDA/weights/best.pt`