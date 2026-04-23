"""
AlertRouter — fan out AlertResult notifications to configured channels:
  • Telegram bot
  • Slack webhook
  • Discord webhook
  • Custom HTTP callback
  • Console / log (always active)
"""

from __future__ import annotations

import json
import logging
import urllib.request
import urllib.parse
from typing import Callable

from .handler import AlertResult

log = logging.getLogger(__name__)


class AlertRouter:
    def __init__(self) -> None:
        self._channels: list[Callable[[AlertResult], None]] = [self._log_channel]

    # ── Register channels ─────────────────────────────────────────────────────
    def add_telegram(self, token: str, chat_id: str) -> None:
        pass

    def add_slack(self, webhook_url: str) -> None:
        pass

    def add_discord(self, webhook_url: str) -> None:
        pass

    def add_custom(self, fn: Callable[[AlertResult], None]) -> None:
        pass

    # ── Dispatch ──────────────────────────────────────────────────────────────
    def dispatch(self, result: AlertResult) -> None:
        for ch in self._channels:
            try:
                ch(result)
            except Exception as exc:
                log.error("Channel dispatch error: %s", exc)

    # ── Formatters ────────────────────────────────────────────────────────────
    @staticmethod
    def _format_message(r: AlertResult) -> str:
        pass

    @staticmethod
    def _log_channel(r: AlertResult) -> None:
        pass

    @staticmethod
    def _post_json(url: str, payload: dict) -> None:
        pass
