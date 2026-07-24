import json
import os
import random
import logging

from telegram import Update, InputMediaPhoto
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

import config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


def _listar_imagenes(carpeta: str) -> list[str]:
    if not os.path.isdir(carpeta):
        return []
    return [
        os.path.join(carpeta, f)
        for f in os.listdir(carpeta)
        if f.lower().endswith(config.EXTENSIONES_VALIDAS)
    ]


def _cargar_historial() -> dict:
    if os.path.exists(config.HISTORIAL_FILE):
        with open(config.HISTORIAL_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"parte1": [], "parte2": []}


def _guardar_historial(historial: dict) -> None:
    with open(config.HISTORIAL_FILE, "w", encoding="utf-8") as f:
        json.dump(historial, f, ensure_ascii=False, indent=2)


def _elegir_imagen(carpeta: str, clave: str, historial: dict) -> str | None:
    """Elige una imagen al azar sin repetir hasta agotar la carpeta."""
    todas = _listar_imagenes(carpeta)
    if not todas:
        return None

    usadas = set(historial.get(clave, []))
    disponibles = [img for img in todas if img not in usadas]

    # Si ya se usaron todas, se reinicia el ciclo
    if not disponibles:
        disponibles = todas
        historial[clave] = []

    elegida = random.choice(disponibles)
    historial.setdefault(clave, []).append(elegida)
    return elegida


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await update.message.reply_text(
        "¡Hola! Usa /carrusel para generar un carrusel de 2 imágenes "
        "(una de cada carpeta de stock) con el texto fijo listo para TikTok."
    )


async def carrusel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    historial = _cargar_historial()

    img1 = _elegir_imagen(config.CARPETA_1, "parte1", historial)
    img2 = _elegir_imagen(config.CARPETA_2, "parte2", historial)

    if not img1 or not img2:
        await update.message.reply_text(
            "Faltan imágenes en 'stock/parte1' o 'stock/parte2'. "
            "Añade imágenes a esas carpetas y vuelve a intentarlo."
        )
        return

    _guardar_historial(historial)

    with open(img1, "rb") as f1, open(img2, "rb") as f2:
        media = [
            InputMediaPhoto(f1.read(), caption=config.TEXTO_FIJO),
            InputMediaPhoto(f2.read()),
        ]
        await update.message.reply_media_group(media=media)

    await update.message.reply_text(
        "Listo ✅ Guarda estas imágenes en orden y súbelas a TikTok como carrusel "
        "con el texto que acompaña a la primera imagen."
    )


async def reset_historial(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    _guardar_historial({"parte1": [], "parte2": []})
    await update.message.reply_text("Historial de imágenes usadas reiniciado.")


def main() -> None:
    app = ApplicationBuilder().token(config.BOT_TOKEN).build()

    app.add_handler(CommandHandler("start", start))
    app.add_handler(CommandHandler("carrusel", carrusel))
    app.add_handler(CommandHandler("reset", reset_historial))

    logger.info("Bot iniciado. Esperando comandos...")
    app.run_polling()


if __name__ == "__main__":
    main()
