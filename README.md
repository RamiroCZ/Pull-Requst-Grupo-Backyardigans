# PROYECTO-ANALISIS-Y-DISE-O
KinderFiesta es una plataforma web completa para la búsqueda, registro y calificación de salones infantiles en El Alto, Bolivia.
Permite a los usuarios descubrir salones, ver fotos, consultar horarios, ubicaciones en el mapa y dejar reseñas.
Los administradores pueden aprobar nuevos locales, moderar comentarios y garantizar que la comunidad sea segura y confiable.

REQUISITOS:

-Antes de iniciar, asegúrate de tener instalado lo siguiente:
-Python 3.11 o superior
-MySQL Workbench 8.0 o superior (en ejecución)
-pip (gestor de paquetes de Python)
-Git
-Visual Studio Code (recomendado)

CLONA EL REPOSITORIO:
git clone https://github.com/eateluisalbertomontoyase-glitch/KINDERFIESTA2025EL-ALTO.git
cd KINDERFIESTA2025EL-ALTO

CREA UN ENTORNO:
python -m venv venv

WINDOWS:
venv\Scripts\activate

INSTALA DEPENDENCIAS:
pip install -r requirements.txt

CREA UNA BASE DE DATOS MYSQL:
CREATE DATABASE kinderfiesta CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;
USE kinderfiesta;

CONFIGURA LA CONEXION:
DB_CONFIG = {
    'host': 'localhost',
    'user': 'root',  # Tu usuario MySQL
    'password': 'tu_contraseña',  # Tu contraseña MySQL
    'database': 'kinderfiesta',
    'charset': 'utf8mb4',
    'collation': 'utf8mb4_unicode_ci'
}

EJECUTA:
python app.py

ABRE EL NAVEGADOR:
Usuario: admin@kinderfiesta.com
Contraseña: admin123

USO DE PLATAFORMA
Como usuario:
Ingresa a http://localhost:5000/
Busca salones por nombre o dirección
Visualiza fotos, horarios, contacto y ubicación
Califica con estrellas (1 a 5)
Deja comentarios (máx. 500 caracteres)
Registra un nuevo salón (requiere aprobación del administrador)
Como administrador:
Accede al panel: http://localhost:5000/admin/login

GESTIONA:

Solicitudes de nuevos locales
Comentarios inapropiados
Salones visibles / ocultos
Estadísticas de calificaciones (en mejora)
Seguridad mediante inicio de sesión protegido

SEGURIDAD Y MODERACION

Filtro automático de lenguaje ofensivo
Control de acceso por sesiones (en mejora)
Credenciales protegidas (no subir config.py a GitHub)
Validación de datos del lado del cliente y servidor

CARACTERISTICAS PRINCIPALES
Para usuarios:
Búsqueda por nombre o dirección
Fotos, horarios y contacto
Ubicación mediante Google Maps
Sistema de reseñas con estrellas
Comentarios filtrados
Registro de locales con validación
Para administradores:
Aprobación o rechazo de locales
Edición y eliminación de comentarios
Ocultar o eliminar salones
Estadísticas de uso
Panel seguro


BY:backyardigans
