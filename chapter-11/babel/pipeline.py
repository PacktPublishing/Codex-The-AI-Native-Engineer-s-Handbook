# Simplified routing example, not LunarTech production code.
from importlib import import_module

def translate(text: str, language_code: str) -> str:
    module = import_module(f"babel.languages.{language_code}")
    return module.translate(text)
