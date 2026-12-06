"""Comandos para consultar la información de la tienda."""
import logging
from typing import Any

from telegram import Message, Update
from telegram.ext import ContextTypes

from intents import format_answer, load_knowledge
from keyboards import main_menu_keyboard


logger = logging.getLogger(__name__)
MESSAGE_LIMIT = 3900


async def _reply_with_error(update: Update) -> None:
    if update.effective_message is not None:
        await update.effective_message.reply_text(
            "Ahora mismo no puedo cargar la información de la tienda. "
            "Inténtalo de nuevo más tarde."
        )


def _format_category(
    category: dict[str, Any],
    questions: list[dict[str, Any]],
    company: dict[str, Any],
) -> list[str]:
    heading = f"{category['emoji']} {category['nombre']}"
    parts = [heading]
    parts.extend(
        f"\n{question['pregunta']}\n"
        f"{format_answer(question['respuesta'], company)}"
        for question in questions
    )
    return parts


async def _send_parts(message_target: Message, parts: list[str]) -> None:
    message = ""
    for part in parts:
        if message and len(message) + len(part) + 2 > MESSAGE_LIMIT:
            await message_target.reply_text(message)
            message = ""
        message = f"{message}\n\n{part}" if message else part
    if message:
        await message_target.reply_text(message)


async def _send_categories(
    update: Update,
    category_ids: set[str] | None = None,
    introduction: str | None = None,
) -> None:
    if update.effective_message is None:
        return

    try:
        knowledge = load_knowledge()
        categories = [
            category
            for category in knowledge["categorias"]
            if category_ids is None or category["id"] in category_ids
        ]
        questions_by_category = {
            category["id"]: [
                question
                for question in knowledge["preguntas"]
                if question["categoria"] == category["id"]
            ]
            for category in categories
        }
        parts = [introduction] if introduction else []
        for category in categories:
            parts.extend(
                _format_category(
                    category,
                    questions_by_category[category["id"]],
                    knowledge["empresa"],
                )
            )
        await _send_parts(update.effective_message, parts)
    except (OSError, ValueError, KeyError, TypeError):
        logger.exception("No se pudo cargar la información de la tienda.")
        await _reply_with_error(update)


async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Da la bienvenida e indica qué información puede ofrecer el bot."""
    if update.effective_message is None:
        return

    try:
        knowledge = load_knowledge()
        store_name = knowledge["empresa"]["nombre"]
        if not isinstance(store_name, str) or not store_name.strip():
            raise ValueError("El nombre de la empresa no es válido.")
    except (OSError, ValueError, KeyError, TypeError):
        logger.exception("No se pudo cargar la información de la tienda.")
        await _reply_with_error(update)
        return

    await update.effective_message.reply_text(
        f"¡Hola! Soy el asistente virtual de {store_name}. "
        "Puedo ayudarte con productos, servicio técnico, envíos, pagos, "
        "garantía y contacto. ¿Qué te gustaría consultar?",
        reply_markup=main_menu_keyboard(knowledge["categorias"]),
    )


async def menu(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Muestra el menú principal de categorías."""
    if update.effective_message is None:
        return
    try:
        knowledge = load_knowledge()
        await update.effective_message.reply_text(
            "Selecciona una categoría para consultar:",
            reply_markup=main_menu_keyboard(knowledge["categorias"]),
        )
    except (OSError, ValueError, KeyError, TypeError):
        logger.exception("No se pudo cargar la información de la tienda.")
        await _reply_with_error(update)


async def help_command(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Explica cómo consultar el bot y muestra la información disponible."""
    await _send_categories(
        update,
        introduction=(
            "Escríbeme una pregunta o usa /productos, /servicio, /envios, "
            "/garantia o /contacto para consultar una categoría. "
            "También puedes usar /menu para ver toda la información."
        ),
    )


async def productos(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _send_categories(update, {"productos"})


async def servicio(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _send_categories(update, {"servicio"})


async def envios(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _send_categories(update, {"envios"})


async def garantia(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _send_categories(update, {"garantia"})


async def contacto(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    await _send_categories(update, {"contacto"})
