from __future__ import annotations

import smtplib
from email.message import EmailMessage
from typing import Any

from soma.cortex import Cortex


class MailCortex(Cortex):
    name = "mail"
    version = "0.0.1"
    description = "Sends email through SMTP."
    methods = ["send"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "send":
            return self.send(payload)
        raise ValueError(f"unknown method: {method}")

    def send(self, payload: dict[str, Any]) -> dict[str, Any]:
        config = self.config()
        secrets = self.secrets()
        host = config.get("host") or secrets.get("mail_host")
        port = int(config.get("port", 587))
        user = config.get("user") or secrets.get("mail_user")
        password = secrets.get("mail_password")
        sender = config.get("from") or user
        if not host or not user or not password or not sender:
            raise ValueError("mail is not configured; set host, user, password, and from")

        message = EmailMessage()
        message["From"] = sender
        message["To"] = payload["to"]
        message["Subject"] = payload.get("subject", "")
        message.set_content(payload.get("body", ""))
        if payload.get("html"):
            message.add_alternative(payload["html"], subtype="html")

        with smtplib.SMTP(host, port) as smtp:
            smtp.starttls()
            smtp.login(user, password)
            smtp.send_message(message)

        return {"to": payload["to"], "subject": payload.get("subject", ""), "sent": True}
