from langdetect import detect
from deep_translator import GoogleTranslator

def detect_language(text: str) -> str:
    return detect(text)

def translate_to_english(text: str, source_lang: str) -> str:
    return GoogleTranslator(source=source_lang, target="en").translate(text)

def translate_from_english(text: str, target_lang: str) -> str:
    return GoogleTranslator(source="en", target=target_lang).translate(text)
