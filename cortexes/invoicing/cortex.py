from __future__ import annotations

import uuid
from datetime import date
from typing import Any

from soma.cortex import Cortex


class InvoicingCortex(Cortex):
    name = "invoicing"
    version = "0.0.1"
    description = "Creates and tracks simple invoices."
    methods = ["create", "list", "mark_paid", "render"]

    def handle(self, method: str, payload: dict[str, Any]) -> dict[str, Any]:
        if method == "create":
            return self.create(payload)
        if method == "list":
            return {"invoices": self.load_json("invoices.json", [])}
        if method == "mark_paid":
            return self.mark_paid(payload)
        if method == "render":
            return self.render(payload)
        raise ValueError(f"unknown method: {method}")

    def create(self, payload: dict[str, Any]) -> dict[str, Any]:
        invoices = self.load_json("invoices.json", [])
        items = payload.get("items", [])
        total = sum(float(item["quantity"]) * float(item["unit_price"]) for item in items)
        invoice = {
            "id": uuid.uuid4().hex[:8].upper(),
            "client": payload["client"],
            "items": items,
            "total": total,
            "currency": payload.get("currency", "USD"),
            "issued": payload.get("issued", date.today().isoformat()),
            "due": payload.get("due", date.today().isoformat()),
            "status": "unpaid",
        }
        invoices.append(invoice)
        self.save_json("invoices.json", invoices)
        return {"invoice": invoice}

    def mark_paid(self, payload: dict[str, Any]) -> dict[str, Any]:
        invoices = self.load_json("invoices.json", [])
        invoice_id = payload["id"]
        for invoice in invoices:
            if invoice["id"] == invoice_id:
                invoice["status"] = "paid"
                self.save_json("invoices.json", invoices)
                return {"invoice": invoice}
        raise ValueError(f"unknown invoice: {invoice_id}")

    def render(self, payload: dict[str, Any]) -> dict[str, Any]:
        invoices = self.load_json("invoices.json", [])
        invoice_id = payload["id"]
        for invoice in invoices:
            if invoice["id"] != invoice_id:
                continue
            lines = [
                f"# Invoice {invoice['id']}",
                "",
                f"Client: {invoice['client']}",
                f"Issued: {invoice['issued']}",
                f"Due: {invoice['due']}",
                f"Status: {invoice['status']}",
                "",
                "| Item | Quantity | Unit price | Total |",
                "|---|---|---|---|",
            ]
            for item in invoice["items"]:
                total = float(item["quantity"]) * float(item["unit_price"])
                lines.append(
                    f"| {item['description']} | {item['quantity']} | {item['unit_price']} | {total:.2f} |"
                )
            lines.append("")
            lines.append(f"**Total: {invoice['total']:.2f} {invoice['currency']}**")
            return {"invoice": invoice, "markdown": "\n".join(lines)}
        raise ValueError(f"unknown invoice: {invoice_id}")
