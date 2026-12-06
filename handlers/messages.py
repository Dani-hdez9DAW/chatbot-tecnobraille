"""Respuestas a consultas de texto libre."""
import logging

from telegram import Update
from telegram.ext import ContextTypes

from intents import find_answer, format_answer, load_knowledge


logger = logging.getLogger(__name__)


async def handle_message(
    update: Update,
    _context: ContextTypes.DEFAULT_TYPE,
) -> None:
    """Responde a texto o indica que solo se aceptan consultas escritas."""
    message = update.effective_message
    if message is None:
        return

    try:
        knowledge = load_knowledge()
        if not message.text or not message.text.strip():
            answer = format_answer(
                knowledge["respuestas_generales"]["respuesta_no_texto"],
                knowledge["empresa"],
            )
        else:
            answer = find_answer(message.text, knowledge)
        if answer is None:
            answer = format_answer(
                knowledge["respuestas_generales"]["respuesta_desconocido"],
                knowledge["empresa"],
            )
    except (OSError, ValueError, KeyError, TypeError):
        logger.exception("No se pudo responder a la consulta.")
        await message.reply_text(
            "Ahora mismo no puedo responder a tu consulta. "
            "Inténtalo de nuevo más tarde."
        )
        return

    await message.reply_text(answer)
