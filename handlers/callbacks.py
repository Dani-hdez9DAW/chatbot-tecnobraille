"""Navegación por categorías y preguntas mediante botones inline."""
import logging

from telegram import Update
from telegram.ext import ContextTypes

from intents import format_answer, load_knowledge
from keyboards import answer_keyboard, category_keyboard, main_menu_keyboard


logger = logging.getLogger(__name__)
MENU_TEXT = "Selecciona una categoría para consultar:"
ERROR_TEXT = "No se pudo cargar la información. Inténtalo de nuevo más tarde."


async def handle_callback(
    update: Update,
    context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Procesa las acciones del menú inline."""
    query = update.callback_query
    if query is None:
        return

    data = query.data or ""
    try:
        knowledge = load_knowledge()
        if data == "menu":
            await query.edit_message_text(
                MENU_TEXT,
                reply_markup=main_menu_keyboard(knowledge["categorias"]),
            )
            await query.answer()
            return

        if data == "help":
            await query.edit_message_text(
                "Elige una categoría para ver sus preguntas. "
                "También puedes escribir una pregunta en el chat.",
                reply_markup=main_menu_keyboard(knowledge["categorias"]),
            )
            await query.answer()
            return

        if data.startswith("category:"):
            category_id = data.removeprefix("category:")
            category = next(
                (
                    item
                    for item in knowledge["categorias"]
                    if item["id"] == category_id
                ),
                None,
            )
            if category is None:
                await query.answer(
                    "Esta categoría ya no está disponible.",
                    show_alert=True,
                )
                return
            questions = [
                question
                for question in knowledge["preguntas"]
                if question["categoria"] == category_id
            ]
            await query.edit_message_text(
                f"{category['emoji']} {category['nombre']}\n"
                "Selecciona una pregunta:",
                reply_markup=category_keyboard(questions),
            )
            await query.answer()
            return

        if data.startswith("question:"):
            question_id = int(data.removeprefix("question:"))
            question = next(
                (
                    item
                    for item in knowledge["preguntas"]
                    if item["id"] == question_id
                ),
                None,
            )
            if question is None:
                await query.answer(
                    "Esta pregunta ya no está disponible.",
                    show_alert=True,
                )
                return
            category = next(
                (
                    item
                    for item in knowledge["categorias"]
                    if item["id"] == question["categoria"]
                ),
                None,
            )
            if category is None:
                await query.answer(
                    "Esta pregunta ya no está disponible.",
                    show_alert=True,
                )
                return
            answer = format_answer(
                question["respuesta"],
                knowledge["empresa"],
            )
            await query.edit_message_text(
                f"{question['pregunta']}\n\n{answer}",
                reply_markup=answer_keyboard(category["id"]),
            )
            await query.answer()
            return

        await query.answer(
            "Esta opción ya no está disponible.",
            show_alert=True,
        )
    except (OSError, ValueError, KeyError, TypeError):
        logger.exception("No se pudo procesar la opción del menú.")
        await query.answer(ERROR_TEXT, show_alert=True)
