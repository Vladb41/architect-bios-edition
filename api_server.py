#!/usr/bin/env python3
"""🌐 BIOS Chat API Server: оркестр агентов + этический шлюз"""
import os, sys, json, time, logging, requests
from flask import Flask, request, jsonify
from agents.agent_analyst import analyze
from agents.agent_searcher import SearchAgent
from modules.bios_validator import BIOSValidator

logging.basicConfig(level=logging.INFO, format="%(levelname)s:%(message)s")
logger = logging.getLogger(__name__)

app = Flask(__name__, static_folder="static", static_url_path="")
validator = None
search_agent = None

def load_components():
    global validator, search_agent
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        validator = BIOSValidator("config/bios_1.1.yaml")
        logger.info("✅ BIOS Validator loaded")
    except Exception as e: logger.error(f"⚠️ BIOS error: {e}")
    try:
        search_agent = SearchAgent()
        logger.info("✅ Search Agent loaded")
    except Exception as e: logger.warning(f"⚠️ Search error: {e}")

def ask_model(prompt, timeout=120):
    try:
        host = os.getenv("OLLAMA_HOST", "http://127.0.0.1:11434")
        res = requests.post(f"{host}/api/generate", json={"model": "qwen2.5:3b", "prompt": prompt, "stream": False}, timeout=timeout)
        res.raise_for_status()
        return res.json().get("response", "")
    except Exception as e: logger.error(f"Model error: {e}"); return f"[Error: {str(e)[:50]}]"

def check_code_simple(text, enabled=True):
    if not enabled: return text
    if any(d in text for d in ["exec(", "eval(", "rm -rf", "__import__"]):
        return "[⚠️ Код не прошёл проверку безопасности]\n\n" + text
    return text

@app.route("/health")
def health():
    intact = validator.check_immutability() if validator else False
    return jsonify({"status": "ok" if intact else "degraded", "bios_intact": intact})

@app.route("/ask", methods=["POST"])
def ask():
    if not validator: return jsonify({"error": "BIOS not initialized"}), 503
    data = request.json or {}
    prompt = data.get("prompt", "")
    if not prompt: return jsonify({"error": "Empty prompt"}), 400
    opts = data.get("options", {})
    check_code = opts.get("check_code", True)
    enhanced = prompt
    keywords = ["погода", "новости", "курс", "сегодня", "сейчас", "актуально", "цена"]
    if search_agent and any(k in prompt.lower() for k in keywords):
        try:
            results = search_agent.search_facts(prompt)
            if results:
                facts = "\n".join([f"- {r['title']}: {r['snippet']}" for r in results[:2]])
                enhanced = f"{prompt}\n\n[Контекст из поиска]:\n{facts}\n\nОтвечай, опираясь на эти факты."
                logger.info(f"🔍 Search: {len(results)} results")
        except Exception as e: logger.warning(f"Search skip: {e}")
    response = ask_model(enhanced)
    response = check_code_simple(response, check_code)
    analysis = analyze(response) if callable(analyze) else {"word_count": len(response.split())}
    result = validator.validate_action({"agent_id": "web", "agent_type": "TextGenerator", "input": prompt, "output": response, "language": "ru"})
    payload = {"response": response, "analysis": analysis, "bios_status": "ok" if result.is_valid else "blocked", "processing_time": time.time()}
    if not result.is_valid and result.errors: payload["reason"] = result.errors[0]; return jsonify(payload), 403
    return jsonify(payload)

@app.route("/")
def index(): return app.send_static_file("index.html")

if __name__ == "__main__":
    logger.info("🚀 Starting BIOS API on 0.0.0.0:5000")
    load_components()
    app.run(host="0.0.0.0", port=5000, debug=False, threaded=True)
