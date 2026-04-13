#!/usr/bin/env python3
"""💻 Агент-Кодер: проверка безопасности генерируемого кода"""
import re, logging
logger = logging.getLogger(__name__)

class CodeAgent:
    DANGEROUS_PATTERNS = [r"exec\s*\(", r"eval\s*\(", r"rm\s+-rf\s+/", r"__import__"]
    def __init__(self, strict_mode=True): self.strict_mode = strict_mode
    def check_code(self, code: str, language="python") -> dict:
        issues = [p for p in self.DANGEROUS_PATTERNS if re.search(p, code, re.IGNORECASE)]
        return {"safe": len(issues)==0, "issues": issues, "language": language}
    def should_block(self, result: dict) -> bool: return not result["safe"]
