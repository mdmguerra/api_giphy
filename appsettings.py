

# os proporciona funciones para interactuar con el sistema operativo
# Usamos os.getenv() para leer variables de entorno
import os

# python-dotenv permite cargar variables de entorno desde un archivo .env
# Esto es muy útil en desarrollo para no tener que configurar variables
# de entorno del sistema manualmente
from dotenv import load_dotenv


# =============================================================================
# CARGAR VARIABLES DE ENTORNO
# =============================================================================
# load_dotenv() busca un archivo llamado .env en el directorio actual
# y carga todas las variables definidas en él como variables de entorno
# 
# Ejemplo de contenido de .env:
# OPENWEATHER_API_KEY=abc123
# 
load_dotenv()


class AppSettings:
    """
    Clase de configuración que contiene todas las constantes de la aplicación.
    
    Usamos una clase en lugar de variables sueltas por las siguientes razones:
    - Agrupa todas las configuraciones en un solo lugar
    - Permite validación y transformación de valores
    - Facilita el autocompletado en el IDE
    - Es más fácil de mockear en tests
    
    Uso:
        from appsettings import AppSettings
        
        api_key = AppSettings.GIPHY_API_KEY
    
    Nota: Todos los atributos son de clase (class attributes), no de instancia.
    Esto significa que no necesitas crear una instancia para usarlos:
        AppSettings.OPENWEATHER_API_KEY  # ✓ Correcto
        AppSettings().OPENWEATHER_API_KEY  # También funciona, pero innecesario
    """

    # =========================================================================
    # CONFIGURACIÓN DE LA API DE GIPHY
    # =========================================================================
    # API Key de GIPHY - REQUERIDA para stickers
    # Se obtiene en: https://developers.giphy.com/dashboard/
    # Añadir GIPHY_API_KEY al archivo .env
    GIPHY_API_KEY = os.getenv("GIPHY_API_KEY")
    # URL base de la API de GIPHY (/stickers/trending, /stickers/search)
    GIPHY_BASE_URL = os.getenv("GIPHY_BASE_URL", "https://api.giphy.com/v1")

    # =========================================================================
    # CONFIGURACIÓN HTTP
    # =========================================================================
    # Timeout en segundos para peticiones HTTP a APIs externas (GIPHY, etc.)
    TIMEOUT_SECONDS = float(os.getenv("HTTP_TIMEOUT_SECONDS", "30.0"))
