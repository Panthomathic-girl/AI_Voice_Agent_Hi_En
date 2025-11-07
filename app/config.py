# app/config.py
# Unified configuration for both Hindi and English voice agents.
# Set LANGUAGE = "hi" for Hindi agent, LANGUAGE = "en" for English agent.
import os
from dotenv import load_dotenv

load_dotenv()

# -------------------------------------------------------------------------
# LANGUAGE SWITCH (set per-agent in views.py or via environment variable)
# -------------------------------------------------------------------------
LANGUAGE = os.getenv("LANGUAGE", "hi").lower()   # default = Hindi

# -------------------------------------------------------------------------
# API KEYS
# -------------------------------------------------------------------------
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or "your-gemini-api-key-here"
GROQ_API_KEY   = os.getenv("GROQ_API_KEY")   or "your-groq-api-key-here"

# -------------------------------------------------------------------------
# AUDIO SETTINGS
# -------------------------------------------------------------------------
SAMPLE_RATE       = 16000
RECORD_SECONDS    = 5

# Whisper model – English-only model is faster & more accurate for English
WHISPER_MODEL_NAME = "small.en" if LANGUAGE == "en" else "small"

# -------------------------------------------------------------------------
# TTS SETTINGS
# -------------------------------------------------------------------------
# XTTS models support both languages (use same model, language flag is passed at runtime)
COQUI_MODEL_NAME  = "tts_models/multilingual/multi-dataset/xtts_v2"
KOKORO_MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"
FALLBACK_TTS      = "gtts"

# -------------------------------------------------------------------------
# LLM MODELS (Updated for 2025)
# -------------------------------------------------------------------------
GEMINI_MODEL = "gemini-2.5-flash"          # Fast, multilingual (updated from 1.5)
GROQ_MODEL   = "llama-3.1-8b-instant"            # Reliable, fast (updated from 3.1-instant)

# -------------------------------------------------------------------------
# PATHS
# -------------------------------------------------------------------------
TEMP_DIR = "temp_audio"
LOG_DIR  = "logs"
os.makedirs(TEMP_DIR, exist_ok=True)
os.makedirs(LOG_DIR,  exist_ok=True)

# -------------------------------------------------------------------------
# LANGUAGE-SPECIFIC MAPPINGS (used by modules/tts.py, llm.py, stt.py)
# -------------------------------------------------------------------------
VOICE_MAP = {
    "hi": "hi-IN-SwaraNeural",
    "en": "en-US-AnaNeural"
}

# Whisper language code for forced detection
WHISPER_LANG = {
    "hi": None,      # auto-detect (Hindi + English)
    "en": "en"       # force English
}

# Coqui / Kokoro language code
COQUI_LANG = {
    "hi": "hin",
    "en": "eng"
}







# # Updated app/config.py
# # No major changes, but added comments for production.
# import os
# from dotenv import load_dotenv

# load_dotenv()

# # === API KEYS ===
# GEMINI_API_KEY = os.getenv("GEMINI_API_KEY") or "your-gemini-api-key-here"
# GROQ_API_KEY = os.getenv("GROQ_API_KEY") or "your-groq-api-key-here"

# # === AUDIO SETTINGS ===
# SAMPLE_RATE = 16000
# RECORD_SECONDS = 5
# WHISPER_MODEL_NAME = "small"  # 'small' for multilingual support (Hindi/English)

# # === TTS SETTINGS ===
# COQUI_MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"  # Supports Hindi
# KOKORO_MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"  # Consistent
# FALLBACK_TTS = "gtts"  # Fallback

# # === GEMINI MODEL ===
# GEMINI_MODEL = "gemini-2.5-flash"  # Fast model

# # === GROQ MODEL ===
# GROQ_MODEL = "llama-3.1-8b-instant"

# # === PATHS ===
# TEMP_DIR = "temp_audio"
# LOG_DIR = "logs"
# os.makedirs(TEMP_DIR, exist_ok=True)
# os.makedirs(LOG_DIR, exist_ok=True)