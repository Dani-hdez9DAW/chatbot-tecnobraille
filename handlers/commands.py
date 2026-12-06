"""Comandos del bot de Telegram."""
import json
import logging
from pathlib import Path

from telegram import Update
from telegram.ext import ContextTypes


logger = logging.getLogger(__name__)
KNOWLEDGE_PATH = Path(__file__).resolve().parents[1] / "knowledge.json"


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Da la bienvenida e indica qué información puede ofrecer el bot."""
    if update.message is None:
        return

    try:
        with KNOWLEDGE_PATH.open(encoding="utf-8") as knowledge_file:
            knowledge = json.load(knowledge_file)
        store_name = knowledge["empresa"]["nombre"]
        if not isinstance(store_name, str) or not store_name.strip():
            raise ValueError("El nombre de la empresa no es válido.")
    except (OSError, json.JSONDecodeError, KeyError, TypeError, ValueError):
        logger.exception("No se pudo cargar la información de la tienda.")
        await update.message.reply_text(
            "Ahora mismo no puedo cargar la información de la tienda. "
            "Inténtalo de nuevo más tarde."
        )
        return

    await update.message.reply_text(
        f"¡Hola! Soy el asistente virtual de {store_name}. "
        "Puedo ayudarte con productos, servicio técnico, envíos, pagos, "
        "garantía y contacto. ¿Qué te gustaría consultar?"
    )
