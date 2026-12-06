"""Normalización de consultas y búsqueda en la base de conocimiento."""
import json
import re
import unicodedata
from pathlib import Path
from typing import Any


KNOWLEDGE_PATH = Path(__file__).resolve().parent / "knowledge.json"
MINIMUM_SCORE = 2
COMPANY_FIELDS = ("nombre", "telefono", "email", "direccion", "horario", "web")


def load_knowledge() -> dict[str, Any]:
    """Carga la base de conocimiento del proyecto."""
    with KNOWLEDGE_PATH.open(encoding="utf-8") as knowledge_file:
        return json.load(knowledge_file)


def normalize_text(text: str) -> str:
    """Convierte texto a minúsculas, sin diacríticos ni puntuación."""
    decomposed = unicodedata.normalize("NFD", text.lower())
    without_diacritics = "".join(
        character
        for character in decomposed
        if unicodedata.category(character) != "Mn"
    )
    return "".join(
        " " if unicodedata.category(character).startswith("P") else character
        for character in without_diacritics
    ).strip()


def format_answer(answer: str, company: dict[str, Any]) -> str:
    """Sustituye los marcadores de empresa conocidos en una respuesta."""
    values = {
        field: str(company[field])
        for field in COMPANY_FIELDS
        if field in company
    }
    return re.sub(
        r"\{(" + "|".join(COMPANY_FIELDS) + r")\}",
        lambda match: values.get(match.group(1), match.group(0)),
        answer,
    )


def find_answer(
    user_text: str,
    knowledge: dict[str, Any] | None = None,
) -> str | None:
    """Devuelve la respuesta mejor puntuada si supera el mínimo establecido."""
    if knowledge is None:
        knowledge = load_knowledge()

    normalized_text = f" {normalize_text(user_text)} "
    best_score = 0
    best_answer: str | None = None

    for question in knowledge["preguntas"]:
        score = 0
        for keyword in question["palabras_clave"]:
            normalized_keyword = normalize_text(keyword)
            if normalized_keyword and f" {normalized_keyword} " in normalized_text:
                word_count = len(normalized_keyword.split())
                score += 1 if word_count == 1 else word_count * 2

        if score > best_score:
            best_score = score
            best_answer = question["respuesta"]

    if best_score < MINIMUM_SCORE:
        return None

    return format_answer(best_answer, knowledge["empresa"])
