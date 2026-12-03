from __future__ import annotations

import uuid
from datetime import date
from typing import Any

from soma.cortex import Cortex


class BillingCortex(Cortex):
    name = "billing"
    version = "0.0.1"
    description = "Tracks subscriptions, payments, and balances."
    methods = ["subscriptions", "add_subscription", "record_payment", "balance", "upcoming"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "subscriptions":
            return {"subscriptions": self.load_json("billing.json", [])}
        if method == "add_subscription":
            return self.add_subscription(payload)
        if method == "record_payment":
            return self.record_payment(payload)
        if method == "balance":
            return self.balance()
        if method == "upcoming":
            return self.upcoming(payload)
        raise ValueError(f"unknown method: {method}")

    def add_subscription(self, payload: dict[str, Any]) -> dict[str, Any]:
        subscriptions = self.load_json("billing.json", [])
        subscription = {
            "id": uuid.uuid4().hex,
            "name": payload["name"],
            "amount": float(payload["amount"]),
            "currency": payload.get("currency", "USD"),
            "interval": payload.get("interval", "monthly"),
            "next_due": payload["next_due"],
            "payments": [],
        }
        subscriptions.append(subscription)
        self.save_json("billing.json", subscriptions)
        return {"subscription": subscription}

    def record_payment(self, payload: dict[str, Any]) -> dict[str, Any]:
        subscriptions = self.load_json("billing.json", [])
        subscription_id = payload["subscription"]
        payment = {
            "amount": float(payload["amount"]),
            "date": payload.get("date", date.today().isoformat()),
            "note": payload.get("note", ""),
        }
        for subscription in subscriptions:
            if subscription["id"] == subscription_id:
                subscription.setdefault("payments", []).append(payment)
                self.save_json("billing.json", subscriptions)
                return {"subscription": subscription, "payment": payment}
        raise ValueError(f"unknown subscription: {subscription_id}")

    def balance(self) -> dict[str, Any]:
        subscriptions = self.load_json("billing.json", [])
        total_due = sum(float(subscription["amount"]) for subscription in subscriptions)
        total_paid = sum(
            float(payment["amount"])
            for subscription in subscriptions
            for payment in subscription.get("payments", [])
        )
        return {"total_due": total_due, "total_paid": total_paid, "balance": total_due - total_paid}

    def upcoming(self, payload: dict[str, Any]) -> dict[str, Any]:
        within_days = int(payload.get("within_days", 30))
        today = date.today()
        limit = today.toordinal() + within_days
        upcoming = []
        for subscription in self.load_json("billing.json", []):
            try:
                due = date.fromisoformat(subscription["next_due"])
            except (KeyError, ValueError):
                continue
            if today.toordinal() <= due.toordinal() <= limit:
                upcoming.append(subscription)
        return {"upcoming": upcoming}
