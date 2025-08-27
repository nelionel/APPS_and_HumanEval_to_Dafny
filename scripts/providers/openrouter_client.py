from __future__ import annotations

import os
import requests
from typing import Any, Dict, Tuple, List


def call(model: str, system_prompt: str, user_prompt: str, *, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	"""Call OpenRouter chat API and return (content, transcript, usage).

	Requires OPENROUTER_API_KEY. Honors OPENROUTER_BASE_URL (default https://openrouter.ai/api/v1).
	"""
	api_key = os.getenv("OPENROUTER_API_KEY")
	if not api_key:
		raise RuntimeError("OPENROUTER_API_KEY not set")
	base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
	headers = {
		"Authorization": f"Bearer {api_key}",
		"Content-Type": "application/json",
		"HTTP-Referer": os.getenv("OPENROUTER_SITE_URL", "http://localhost"),
		"X-Title": os.getenv("OPENROUTER_APP_NAME", "Translate_to_Dafny Stage Runner"),
	}
	payload = {
		"model": model,
		"messages": [
			{"role": "system", "content": system_prompt},
			{"role": "user", "content": user_prompt},
		],
		"temperature": 0.2,
		"top_p": 0.95,
		"n": 1,
		"max_tokens": 800,
	}
	resp = requests.post(base_url + "/chat/completions", headers=headers, json=payload, timeout=timeout)
	data = resp.json()
	if resp.status_code >= 400:
		raise RuntimeError(f"OpenRouter error {resp.status_code}: {data}")
	choices = data.get("choices") or []
	content = (choices[0].get("message", {}).get("content", "") if choices else "").strip()

	sep = "=" * 50
	transcript = "\n".join([
		sep,
		stage_label,
		f"MODEL: {model}",
		sep,
		"\n=== SYSTEM ===\n" + system_prompt.strip(),
		"\n=== USER ===\n" + user_prompt.strip(),
		"\n=== RESPONSE ===\n" + content,
	]) + "\n"

	usage: Dict[str, Any] = {
		"model": model,
		"max_tokens": 800,
		"thinking_budget_tokens": None,
		"input_tokens_used": None,
		"output_tokens_used": None,
	}
	try:
		u = data.get("usage") or {}
		usage["input_tokens_used"] = u.get("prompt_tokens")
		usage["output_tokens_used"] = u.get("completion_tokens")
	except Exception:
		pass
	return content, transcript, usage


def call_messages(model: str, system_prompt: str, messages: List[Dict[str, str]], *, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	"""Multi-turn call for OpenRouter-compatible chat endpoints."""
	api_key = os.getenv("OPENROUTER_API_KEY")
	if not api_key:
		raise RuntimeError("OPENROUTER_API_KEY not set")
	base_url = os.getenv("OPENROUTER_BASE_URL", "https://openrouter.ai/api/v1").rstrip("/")
	headers = {
		"Authorization": f"Bearer {api_key}",
		"Content-Type": "application/json",
		"HTTP-Referer": os.getenv("OPENROUTER_SITE_URL", "http://localhost"),
		"X-Title": os.getenv("OPENROUTER_APP_NAME", "Translate_to_Dafny Stage Runner"),
	}
	payload = {
		"model": model,
		"messages": ([{"role": "system", "content": system_prompt}] if system_prompt else []) + messages,
		"temperature": 0.2,
		"top_p": 0.95,
		"n": 1,
		"max_tokens": 800,
	}
	resp = requests.post(base_url + "/chat/completions", headers=headers, json=payload, timeout=timeout)
	data = resp.json()
	if resp.status_code >= 400:
		raise RuntimeError(f"OpenRouter error {resp.status_code}: {data}")
	choices = data.get("choices") or []
	content = (choices[0].get("message", {}).get("content", "") if choices else "").strip()

	sep = "=" * 50
	transcript = "\n".join([
		sep,
		stage_label,
		f"MODEL: {model}",
		sep,
		"\n=== SYSTEM ===\n" + (system_prompt or "").strip(),
		"\n=== MESSAGES ===\n" + "\n\n".join([f"[{m.get('role','user').upper()}]\n{str(m.get('content','')).strip()}" for m in messages]),
		"\n=== RESPONSE ===\n" + content,
	]) + "\n"

	usage: Dict[str, Any] = {
		"model": model,
		"max_tokens": 800,
		"thinking_budget_tokens": None,
		"input_tokens_used": None,
		"output_tokens_used": None,
	}
	try:
		u = data.get("usage") or {}
		usage["input_tokens_used"] = u.get("prompt_tokens")
		usage["output_tokens_used"] = u.get("completion_tokens")
	except Exception:
		pass
	return content, transcript, usage



