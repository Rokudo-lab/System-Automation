import json
import re
from datetime import datetime
from pathlib import Path
from typing import Any


# Keywords used to match ticket descriptions.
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
	# Reads and validate the JSON ticket list before routing it.
	with path.open("r", encoding="utf-8") as ticket_file:
		tickets = json.load(ticket_file)
	if not isinstance(tickets, list):
		raise ValueError(f"{path} must contain a JSON list of tickets.")
	if not all(isinstance(ticket, dict) for ticket in tickets):
		raise ValueError(f"Every ticket in {path} must be a JSON object.")
	return tickets


def classify_ticket(ticket: dict[str, Any]) -> str | None:
	# Scores the headline and issue text against department keywords.
	text = " ".join(
		value
		for key in ("issue_headline", "issue")
		if isinstance((value := ticket.get(key)), str)
	).casefold()
	matches = {
		department: sum(
			bool(re.search(rf"(?<!\w){re.escape(keyword)}(?!\w)", text))
			for keyword in keywords
		)
		for department, keywords in DEPARTMENTS.items()
	}
	best_department = max(matches, key=lambda department: matches[department])
	return best_department if matches[best_department] else None


def route_tickets(
	tickets_path: Path | None = None,
	log_path: Path | None = None,
) -> list[tuple[str, str]]:
	# Routes unmatched and records only newly applied routes.
	tickets_path = tickets_path or Path(__file__).with_name("tickets.json")
	log_path = log_path or Path(__file__).with_name("routing.log")
	tickets = load_tickets(tickets_path)
	new_routes: list[tuple[str, str]] = []

	for ticket in tickets:
		department = classify_ticket(ticket)
		if department is None:
			continue

		if ticket.get("routed_to") != department:
			ticket_id = str(ticket.get("ticket_id", "unknown"))
			ticket["routed_to"] = department
			new_routes.append((ticket_id, department))

	if new_routes:
		# Save routing changes back to tickets.json.
		with tickets_path.open("w", encoding="utf-8") as ticket_file:
			json.dump(tickets, ticket_file, indent=2)
			ticket_file.write("\n")

		# Add a timestamp for every ticket newly routed.
		timestamp = datetime.now().astimezone().isoformat(timespec="seconds")
		with log_path.open("a", encoding="utf-8") as log_file:
			for ticket_id, department in new_routes:
				log_file.write(
					f"{timestamp} - Ticket {ticket_id} routed to {department}\n"
				)

	return new_routes


def main() -> None:
	# Print a summary of the applied routes.
	new_routes = route_tickets()
	if not new_routes:
		print("No new ticket routes.")
		return

	for ticket_id, department in new_routes:
		print(f"Ticket {ticket_id} routed to {department}.")

if __name__ == "__main__":
	main()