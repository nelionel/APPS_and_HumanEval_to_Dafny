from __future__ import annotations

from typing import Any, Dict, Tuple


def call(model: str, system_prompt: str, user_prompt: str, *, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	"""No-op provider: returns user_prompt as content and a minimal transcript.

	Useful for offline debugging without API keys.
	"""
	content = user_prompt.strip()
	transcript = "\n".join([
		"=" * 50,
		stage_label,
		f"MODEL: noop",
		"=" * 50,
		"\n=== SYSTEM ===\n" + system_prompt.strip(),
		"\n=== USER ===\n" + user_prompt.strip(),
		"\n=== RESPONSE ===\n" + content,
	]) + "\n"
	usage: Dict[str, Any] = {
		"model": "noop",
		"max_tokens": 0,
		"thinking_budget_tokens": 0,
		"input_tokens_used": 0,
		"output_tokens_used": 0,
	}
	return content, transcript, usage




