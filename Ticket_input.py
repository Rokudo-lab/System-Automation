import json
from datetime import datetime
from pathlib import Path
from typing import Any


DATE_FORMATS = ("%d-%b-%y", "%d-%b-%Y", "%Y-%m-%d")


def prompt_required(label: str) -> str:
	while True:
		value = input(f"{label}: ").strip()
		if value:
			return value
		print("This field is required.")


def prompt_date(label: str) -> str:
	while True:
		value = prompt_required(f"{label} (DD-Mon-YY or YYYY-MM-DD)")
		for date_format in DATE_FORMATS:
			try:
				return datetime.strptime(value, date_format).date().isoformat()
			except ValueError:
				continue
		print("Enter a valid date, such as 07-Dec-17 or 2017-12-07.")


def collect_ticket() -> dict[str, str]:
	print("\nCreate an IT support ticket")
	print("Enter the details below. Dates are saved as YYYY-MM-DD.\n")

	return {
		"requested_by": prompt_required("Requested by"),
		"requested_on": prompt_date("Requested on"),
		"email": prompt_required("E-mail"),
		"issue_headline": prompt_required("Issue headline"),
		"issue": prompt_required("Issue description"),
	}


def load_tickets(path: Path = Path("tickets.json")) -> list[dict[str, Any]]:
	if not path.exists():
		return []
	with path.open("r", encoding="utf-8") as ticket_file:
		tickets = json.load(ticket_file)
	if not isinstance(tickets, list):
		raise ValueError(f"{path} must contain a JSON list of tickets.")
	return tickets


def save_ticket(ticket: dict[str, str], path: Path = Path("tickets.json")) -> None:
	tickets = load_tickets(path)
	tickets.append(ticket)
	with path.open("w", encoding="utf-8") as ticket_file:
		json.dump(tickets, ticket_file, indent=2)
		ticket_file.write("\n")


def main() -> None:
	ticket = collect_ticket()
	save_ticket(ticket)
	print("\nTicket saved to tickets.json.")


if __name__ == "__main__":
	main()
