"""Punto de entrada del bot de Telegram."""
import logging

from telegram import Update
from telegram.ext import (
    Application,
    CallbackQueryHandler,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from config import TOKEN
from handlers.commands import (
    contacto,
    envios,
    garantia,
    help_command,
    menu,
    productos,
    servicio,
    start,
)
from handlers.messages import handle_message
from handlers.callbacks import handle_callback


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
    command_handlers = (
        ("start", start),
        ("menu", menu),
        ("help", help_command),
        ("productos", productos),
        ("servicio", servicio),
        ("envios", envios),
        ("garantia", garantia),
        ("contacto", contacto),
    )
    for command_name, handler in command_handlers:
        application.add_handler(CommandHandler(command_name, handler))
    application.add_handler(CallbackQueryHandler(handle_callback))
    application.add_handler(MessageHandler(filters.ALL, handle_message))
    application.add_error_handler(error_handler)
    application.run_polling()


if __name__ == "__main__":
    main()
