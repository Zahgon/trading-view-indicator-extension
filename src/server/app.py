"""
Flask webhook server.
Receives TradingView alert POST requests and processes them through
the indicator engine and notification router.
"""

from __future__ import annotations

import logging
import os
from datetime import datetime
from typing import Optional

from flask import Flask, Response, jsonify, request

from ..alerts.parser  import AlertParser
from ..alerts.handler import AlertHandler
from ..alerts.router  import AlertRouter
from ..utils.data_fetcher import DataFetcher

log = logging.getLogger(__name__)


def create_app(
    fetcher: Optional[DataFetcher] = None,
    router:  Optional[AlertRouter] = None,
) -> Flask:
    app = Flask(__name__)

    parser  = AlertParser()
    handler = AlertHandler(fetcher)
    _router = router or AlertRouter()

    # ── Health check ──────────────────────────────────────────────────────────
    @app.get("/")
    @app.get("/health")
    def health() -> Response:
        pass

    # ── Webhook endpoint ──────────────────────────────────────────────────────
    @app.post("/webhook")
    @app.post("/alert")
    def webhook() -> Response:
        pass

    # ── Signal endpoint (direct query) ────────────────────────────────────────
    @app.get("/signal/<ticker>")
    def signal(ticker: str) -> Response:
        pass

    return app
