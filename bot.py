"""Punto de entrada del bot de Telegram."""
import logging

from telegram import Update
from telegram.ext import Application, ContextTypes
from telegram.ext import CommandHandler

from config import TOKEN
from handlers.commands import start


logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO,
)
logger = logging.getLogger(__name__)


async def error_handler(update: object, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Registra los errores y responde con un mensaje no técnico."""
    logger.error("Error al procesar una actualización.", exc_info=context.error)
    if isinstance(update, Update) and update.effective_message is not None:
        await update.effective_message.reply_text(
            "Ha ocurrido un problema. Inténtalo de nuevo más tarde."
        )


def main() -> None:
    application = Application.builder().token(TOKEN).build()
    application.add_handler(CommandHandler("start", start))
    application.add_error_handler(error_handler)
    application.run_polling()


if __name__ == "__main__":
    main()
