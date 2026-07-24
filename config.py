import os

# Token de tu bot de Telegram (te lo da @BotFather)
BOT_TOKEN = os.environ.get("TELEGRAM_BOT_TOKEN", "8617347328:AAHOf7XL-8IdTmFoTMbfdUR0Cduuq0LzZT0")

# Carpetas de stock
STOCK_DIR = os.path.join(os.path.dirname(__file__), "stock")
CARPETA_1 = os.path.join(STOCK_DIR, "parte1")
CARPETA_2 = os.path.join(STOCK_DIR, "parte2")

# Archivo donde se guarda qué imágenes ya se usaron (para no repetir)
HISTORIAL_FILE = os.path.join(os.path.dirname(__file__), "historial.json")

# Texto fijo que se manda siempre como caption del carrusel
TEXTO_FIJO = (
    "Escribe aquí el texto que siempre quieres que acompañe al carrusel."
)

# Extensiones de imagen válidas
EXTENSIONES_VALIDAS = (".jpg", ".jpeg", ".png", ".webp")
