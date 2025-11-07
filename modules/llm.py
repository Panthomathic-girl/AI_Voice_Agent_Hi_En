# Updated modules/llm.py
# Changes: Validate API keys at init. If missing, fallback to dummy response. Detailed errors without crashing.
# Auto-detect lang improved. Reduced max_tokens=150 for speed.
import google.generativeai as genai
from groq import Groq
import logging
from app.config import GEMINI_API_KEY, GROQ_API_KEY, GEMINI_MODEL, GROQ_MODEL, LANGUAGE

logging.basicConfig(level=logging.INFO)

# Validate keys at module load
if not GEMINI_API_KEY or GEMINI_API_KEY.startswith("your-"):
    logging.warning("GEMINI_API_KEY missing/invalid – LLM fallback to dummy. Set in .env!")
if not GROQ_API_KEY or GROQ_API_KEY.startswith("your-"):
    logging.warning("GROQ_API_KEY missing/invalid – LLM fallback to dummy. Set in .env!")

genai.configure(api_key=GEMINI_API_KEY)
gemini_model = None
if GEMINI_API_KEY and not GEMINI_API_KEY.startswith("your-"):
    try:
        gemini_model = genai.GenerativeModel(GEMINI_MODEL)
    except Exception as e:
        logging.error(f"Gemini init failed: {e}")
        gemini_model = None

groq_client = None
if GROQ_API_KEY and not GROQ_API_KEY.startswith("your-"):
    try:
        groq_client = Groq(api_key=GROQ_API_KEY)
    except Exception as e:
        logging.error(f"Groq init failed: {e}")
        groq_client = None

def detect_lang(text: str) -> str:
    eng_chars = sum(1 for c in text if c.isalpha() and 'a' <= c.lower() <= 'z')
    total_chars = sum(1 for c in text if c.isalpha())
    return 'en' if total_chars > 0 and eng_chars / total_chars > 0.7 else LANGUAGE

def gemini_response(user_text, lang=LANGUAGE):
    detected_lang = detect_lang(user_text)
    if not user_text.strip():
        return "I didn't hear anything. Please speak again." if detected_lang == 'en' else "मैंने कुछ नहीं सुना। कृपया फिर से बोलें।"
    
    if not gemini_model:
        logging.warning("Gemini not available – missing key")
        return "LLM unavailable. Set GEMINI_API_KEY in .env." if detected_lang == 'en' else "LLM उपलब्ध नहीं। .env में GEMINI_API_KEY सेट करें।"
    
    try:
        if detected_lang == 'en':
            prompt = f"You are a helpful voice assistant. Respond naturally and concisely in English. Plain text only.\nUser: {user_text}\nAssistant:"
        else:
            prompt = f"आप एक सहायक वॉयस असिस्टेंट हैं। स्वाभाविक और संक्षिप्त रूप से हिंदी में उत्तर दें। सादा टेक्स्ट।\nउपयोगकर्ता: {user_text}\nसहायक:"
        response = gemini_model.generate_content(prompt)
        reply = response.text.strip()
        logging.info(f"Gemini ({detected_lang}): {reply}")
        return reply
    except Exception as e:
        logging.error(f"Gemini DETAILED ERROR: {type(e).__name__}: {str(e)}")
        print(f"Gemini FULL ERROR: {e}")
        return None

def groq_response(user_text, lang=LANGUAGE):
    detected_lang = detect_lang(user_text)
    if not user_text.strip():
        return "I didn't hear anything. Please speak again." if detected_lang == 'en' else "मैंने कुछ नहीं सुना। कृपया फिर से बोलें।"
    
    if not groq_client:
        logging.warning("Groq not available – missing key")
        return "LLM unavailable. Set GROQ_API_KEY in .env." if detected_lang == 'en' else "LLM उपलब्ध नहीं। .env में GROQ_API_KEY सेट करें।"
    
    try:
        if detected_lang == 'en':
            prompt = f"You are a helpful voice assistant. Respond naturally and concisely in English. Plain text only.\nUser: {user_text}\nAssistant:"
        else:
            prompt = f"आप एक सहायक वॉयस असिस्टेंट हैं। स्वाभाविक और संक्षिप्त रूप से हिंदी में उत्तर दें। सादा टेक्स्ट।\nउपयोगकर्ता: {user_text}\nसहायक:"
        response = groq_client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model=GROQ_MODEL,
            temperature=0.5,
            max_tokens=150  # Further reduced for speed
        )
        reply = response.choices[0].message.content.strip()
        logging.info(f"Groq ({detected_lang}): {reply}")
        return reply
    except Exception as e:
        logging.error(f"Groq DETAILED ERROR: {type(e).__name__}: {str(e)}")
        print(f"Groq FULL ERROR: {e}")
        return None

# Unified response with fallback
def get_llm_response(user_text, llm_mode="gemini", lang=LANGUAGE):
    detected_lang = detect_lang(user_text)
    try:
        if llm_mode == "gemini":
            reply = gemini_response(user_text, detected_lang)
            if reply is None:
                logging.warning("Gemini failed, falling back to Groq")
                reply = groq_response(user_text, detected_lang)
        else:
            reply = groq_response(user_text, detected_lang)
            if reply is None:
                logging.warning("Groq failed, falling back to Gemini")
                reply = gemini_response(user_text, detected_lang)
        
        if reply is None:
            error_msg = "LLM unavailable. Set API keys in .env." if detected_lang == 'en' else "LLM उपलब्ध नहीं। .env में API keys सेट करें।"
            logging.error(f"Both LLMs failed for '{user_text}'")
            return error_msg
        return reply
    except Exception as e:
        logging.error(f"LLM fallback error: {e}")
        return "Sorry, I couldn't process that." if detected_lang == 'en' else "क्षमा करें, मैं इसे प्रोसेस नहीं कर सका।"