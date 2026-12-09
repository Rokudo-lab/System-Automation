import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any


DEPARTMENTS: dict[str, tuple[str, ...]] = {
	"IT": (
		"computer",
		"laptop",
		"desktop",
		"software",
		"hardware",
		"network",
		"wifi",
		"wi-fi",
		"printer",
		"email",
		"password",
		"login",
		"account",
		"system",
		"systems",
		"application",
		"slow",
	),
	"HR": (
		"human resources",
		"payroll",
		"salary",
		"benefits",
		"leave",
		"vacation",
		"sick leave",
		"employee",
		"recruitment",
		"hiring",
		"onboarding",
		"workplace conduct",
		"harassment",
		"performance review",
	),
	"Facilities": (
		"maintenance",
		"facilities",
		"facility",
		"repair",
		"broken",
		"leak",
		"plumbing",
		"heating",
		"cooling",
		"air conditioning",
		"light",
		"building",
		"office",
		"door",
		"furniture",
		"restroom",
		"elevator",
		"cleaning",
		"power outage",
	),
}


def load_tickets(path: Path) -> list[dict[str, Any]]:
	with path.open("r", encoding="utf-8") as ticket_file:
		tickets = json.load(ticket_file)
	if not isinstance(tickets, list):
		raise ValueError(f"{path} must contain a JSON list of tickets.")
	if not all(isinstance(ticket, dict) for ticket in tickets):
		raise ValueError(f"Every ticket in {path} must be a JSON object.")
	return tickets

