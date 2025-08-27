from __future__ import annotations

import os
from typing import Any, Dict, Tuple


def call(model: str, system_prompt: str, user_prompt: str, *, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	"""Call Anthropic Messages API and return (content, transcript, usage).

	Requires ANTHROPIC_API_KEY in the environment. Raises RuntimeError if missing
	or if the SDK is not installed.
	"""
	try:
		from anthropic import Anthropic  # type: ignore
	except Exception:
		raise RuntimeError("anthropic package not installed; pip install anthropic")

	api_key = os.getenv("ANTHROPIC_API_KEY")
	if not api_key:
		raise RuntimeError("ANTHROPIC_API_KEY not set")

	client = Anthropic(api_key=api_key)
	msg = client.messages.create(
		model=model,
		max_tokens=800,
		temperature=1.0,
		system=system_prompt,
		messages=[{"role": "user", "content": user_prompt}],
		timeout=timeout,
	)
	parts = getattr(msg, "content", None) or []
	content_segments = []
	for p in parts:
		text = getattr(p, "text", None)
		if isinstance(text, str):
			content_segments.append(text)
	content = "\n".join(content_segments).strip()

	# Build a simple transcript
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
		u = getattr(msg, "usage", None)
		usage["input_tokens_used"] = getattr(u, "input_tokens", None)
		usage["output_tokens_used"] = getattr(u, "output_tokens", None)
	except Exception:
		pass
	return content, transcript, usage


def call_messages(model: str, system_prompt: str, messages: list, *, timeout: float, stage_label: str) -> Tuple[str, str, Dict[str, Any]]:
	"""Multi-turn Anthropic Messages API call. messages is a list of {role, content}.

	Returns (content, transcript, usage).
	"""
	try:
		from anthropic import Anthropic  # type: ignore
	except Exception:
		raise RuntimeError("anthropic package not installed; pip install anthropic")

	api_key = os.getenv("ANTHROPIC_API_KEY")
	if not api_key:
		raise RuntimeError("ANTHROPIC_API_KEY not set")

	client = Anthropic(api_key=api_key)
	msg = client.messages.create(
		model=model,
		max_tokens=800,
		temperature=1.0,
		system=system_prompt or "",
		messages=messages,
		timeout=timeout,
	)
	parts = getattr(msg, "content", None) or []
	content_segments = []
	for p in parts:
		text = getattr(p, "text", None)
		if isinstance(text, str):
			content_segments.append(text)
	content = "\n".join(content_segments).strip()

	# Build a transcript including all messages
	sep = "=" * 50
	transcript_lines = [sep, stage_label, f"MODEL: {model}", sep]
	transcript_lines.append("\n=== SYSTEM ===\n" + (system_prompt or "").strip())
	transcript_lines.append("\n=== MESSAGES ===")
	for m in messages:
		role = m.get("role", "user")
		text = str(m.get("content", "")).strip()
		transcript_lines.append(f"\n[{role.upper()}]\n{text}")
	transcript_lines.append("\n=== RESPONSE ===\n" + content)
	transcript = "\n".join(transcript_lines) + "\n"

	usage: Dict[str, Any] = {
		"model": model,
		"max_tokens": 800,
		"thinking_budget_tokens": None,
		"input_tokens_used": None,
		"output_tokens_used": None,
	}
	try:
		u = getattr(msg, "usage", None)
		usage["input_tokens_used"] = getattr(u, "input_tokens", None)
		usage["output_tokens_used"] = getattr(u, "output_tokens", None)
	except Exception:
		pass
	return content, transcript, usage



