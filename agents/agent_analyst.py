#!/usr/bin/env python3
"""📊 Агент-Аналитик: базовый анализ текста"""
def analyze(text: str) -> dict:
    return {"word_count": len(text.split()), "sentiment": "neutral", "has_question": "?" in text}
