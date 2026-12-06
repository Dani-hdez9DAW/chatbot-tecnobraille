# Chatbot de Telegram para tienda de informática

Asistente virtual de TecnoBraille para consultas sobre productos y servicios de
la tienda. Actualmente responde al comando `/start` con una bienvenida.

## Requisitos
- Python 3.10 o superior
- Una cuenta de Telegram y un bot creado con @BotFather

## Instalación
```bash
python -m venv venv
venv\Scripts\activate        # Windows
# source venv/bin/activate   # Linux / macOS
pip install -r requirements.txt
```

## Configuración
1. Copia `.env.example` a `.env`.
2. Pega tu token de BotFather en `TELEGRAM_TOKEN`.
3. No subas nunca `.env` a GitHub.

## Ejecución
```bash
python bot.py
```

El bot utiliza polling y carga el token de Telegram desde `TELEGRAM_TOKEN` en
`.env`. La información de la tienda se lee de `knowledge.json`.

## Estructura
(TODO)
