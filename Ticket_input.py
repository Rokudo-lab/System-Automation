import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any


# Supported date formats accepted from the terminal.
DATE_FORMATS = ("%d-%b-%y", "%d-%b-%Y", "%Y-%m-%d")


def prompt_required(label: str) -> str:
	# Repeatedly ask until the user enters a valid response.
	while True:
		value = input(f"{label}: ").strip()
		if value:
			return value
		print("This field is required.")


def prompt_date(label: str) -> str:
	# Validates the date before storing it.
	while True:
		value = prompt_required(f"{label} (DD-Mon-YY or YYYY-MM-DD)")
		for date_format in DATE_FORMATS:
			try:
				return datetime.strptime(value, date_format).date().isoformat()
			except ValueError:
				continue
		print("Enter a valid date, such as 07-Dec-17 or 2017-12-07.")


def collect_ticket() -> dict[str, str]:
	# Displays the input instructions and collect all sections for a new ticket.
	print("\nCreate an IT support ticket")
	print("Enter the details below. Dates are saved as YYYY-MM-DD.\n")

	return {
		"ticket_id": generate_ticket_id([]),
		"requested_by": prompt_required("Requested by"),
		"requested_on": prompt_date("Requested on"),
		"email": prompt_required("E-mail"),
		"issue_headline": prompt_required("Issue headline"),
		"issue": prompt_required("Issue description"),
	}


def generate_ticket_id(existing_tickets: list[dict[str, Any]]) -> str:
	# Creates a unique ticket ID that does not match an existing ticket.
	existing_ids = {
		str(ticket.get("ticket_id"))
		for ticket in existing_tickets
		if ticket.get("ticket_id")
	}
	while True:
		ticket_id = uuid.uuid4().hex[:8].upper()
		if ticket_id not in existing_ids:
			return ticket_id


def load_tickets(path: Path = Path("tickets.json")) -> list[dict[str, Any]]:
	# Loads existing tickets from the JSON file.
	if not path.exists():
		return []
	with path.open("r", encoding="utf-8") as ticket_file:
		tickets = json.load(ticket_file)
	if not isinstance(tickets, list):
		raise ValueError(f"{path} must contain a JSON list of tickets.")
	return tickets


def save_ticket(ticket: dict[str, str], path: Path = Path("tickets.json")) -> None:
	# Appends the new ticket to the JSON file.
	tickets = load_tickets(path)
	for existing_ticket in tickets:
		if not existing_ticket.get("ticket_id"):
			existing_ticket["ticket_id"] = generate_ticket_id(tickets)
	if not ticket.get("ticket_id") or ticket["ticket_id"] in [
		str(existing_ticket.get("ticket_id")) for existing_ticket in tickets
	]:
		ticket["ticket_id"] = generate_ticket_id(tickets)
	tickets.append(ticket)
	with path.open("w", encoding="utf-8") as ticket_file:
		json.dump(tickets, ticket_file, indent=2)
		ticket_file.write("\n")


def main() -> None:
	#saves a ticket and confirms the assigned ID.
	ticket = collect_ticket()
	save_ticket(ticket)
	print(f"\nTicket {ticket['ticket_id']} saved to tickets.json.")


if __name__ == "__main__":
	main()
