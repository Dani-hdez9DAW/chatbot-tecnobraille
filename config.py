"""Configuración: lee el token desde .env (nunca escribirlo en el código)."""
import os
from dotenv import load_dotenv

load_dotenv()

TOKEN = os.getenv("TELEGRAM_TOKEN")
if not TOKEN:
    raise SystemExit("Falta TELEGRAM_TOKEN. Crea un archivo .env (ver .env.example).")
