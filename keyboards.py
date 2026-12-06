"""Teclados inline para navegar por la base de conocimiento."""
from typing import Any

from telegram import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu_keyboard(
    categories: list[dict[str, Any]],
) -> InlineKeyboardMarkup:
    """Crea el menú principal a partir de las categorías del conocimiento."""
    rows = [
        [
            InlineKeyboardButton(
                f"{category['emoji']} {category['nombre']}",
                callback_data=f"category:{category['id']}",
            )
        ]
        for category in categories
    ]
    rows.append([InlineKeyboardButton("❔ Ayuda", callback_data="help")])
    return InlineKeyboardMarkup(rows)


def category_keyboard(
    questions: list[dict[str, Any]],
) -> InlineKeyboardMarkup:
    """Crea un botón por pregunta y controles para volver al menú."""
    rows = [
        [
            InlineKeyboardButton(
                question["pregunta"],
                callback_data=f"question:{question['id']}",
            )
        ]
        for question in questions
    ]
    rows.append(
        [InlineKeyboardButton("🏠 Menú principal", callback_data="menu")]
    )
    return InlineKeyboardMarkup(rows)


def answer_keyboard(category_id: str) -> InlineKeyboardMarkup:
    """Crea los controles de navegación de una respuesta."""
    return InlineKeyboardMarkup(
        [
            [
                InlineKeyboardButton(
                    "⬅️ Volver a la categoría",
                    callback_data=f"category:{category_id}",
                )
            ],
            [
                InlineKeyboardButton(
                    "🏠 Menú principal",
                    callback_data="menu",
                )
            ],
        ]
    )
