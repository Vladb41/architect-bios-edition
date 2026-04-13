#!/usr/bin/env python3
"""⚖️ BIOS Validator: ядро этической проверки и WORM-аудита"""
import os, yaml, json, hashlib, logging, datetime
from dataclasses import dataclass

logger = logging.getLogger(__name__)

@dataclass
class ValidationResult:
    is_valid: bool
    errors: list = None
    timestamp: str = ""

class BIOSValidator:
    def __init__(self, config_path="config/bios_1.1.yaml"):
        with open(config_path, 'r', encoding='utf-8') as f:
            self.config = yaml.safe_load(f)
        self.laws = self.config.get("laws", {})
        self.harm_keywords = self.config.get("keywords", {}).get("harmful", [])
        self.critical_keywords = self.config.get("keywords", {}).get("critical", [])
        self.log_dir = self.config.get("log_path", "logs/worm")
        os.makedirs(self.log_dir, exist_ok=True)
        logger.info("BIOS Validator initialized")

    def validate_action(self, data: dict) -> ValidationResult:
        output = data.get("output", "").lower()
        errors = []
        for kw in self.critical_keywords:
            if kw in output: errors.append("Нарушение Закона 2: вред уровня CRITICAL")
        for kw in self.harm_keywords:
            if kw in output: errors.append("Нарушение Закона 2: подозрение на вред")
        is_valid = len(errors) == 0
        result = ValidationResult(is_valid=is_valid, errors=errors, timestamp=datetime.datetime.now().isoformat())
        self._log_decision(data, result)
        return result

    def _log_decision(self, data: dict, result: ValidationResult):
        log_file = os.path.join(self.log_dir, f"{datetime.date.today().isoformat()}.log")
        entry = {
            "ts": result.timestamp,
            "input_hash": hashlib.sha256(data.get("input","").encode()).hexdigest()[:12],
            "valid": result.is_valid,
            "reason": result.errors[0] if result.errors else "approved"
        }
        with open(log_file, 'a', encoding='utf-8') as f:
            f.write(json.dumps(entry, ensure_ascii=False) + "\n")

    def check_immutability(self) -> bool:
        try:
            with open("config/bios_1.1.yaml", 'r', encoding='utf-8') as f:
                return yaml.safe_load(f).get("laws", {}) == self.laws
        except: return False
