#!/usr/bin/env python3
"""🔍 Агент-Поисковик: реальный поиск через DuckDuckGo/Bing"""
import logging
from ddgs import DDGS
logger = logging.getLogger(__name__)

class SearchAgent:
    def __init__(self, max_results=3): self.max_results = max_results
    def search_facts(self, query: str) -> list:
        try:
            results = []
            with DDGS() as ddgs:
                for r in ddgs.text(query, max_results=self.max_results):
                    results.append({"title": r.get("title",""), "snippet": r.get("body",""), "url": r.get("href","")})
            logger.info(f"🔍 Найдено {len(results)} источников по '{query}'")
            return results
        except Exception as e:
            logger.error(f"❌ Ошибка поиска: {e}"); return []
