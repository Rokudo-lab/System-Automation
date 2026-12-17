# System-Automation

A small Python automation that creates support tickets and routes them to
IT, HR, or Facilities based on keywords in the ticket headline and issue.

## Setup

### Prerequisites

- Windows with Python
- A terminal opened in this project directory

Check that Python is available:

```powershell
py --version
```
If `py` is not available, use `python --version` instead.

### Initialize the project

1. Open a PowerShell terminal in the project directory.
2. Confirm that `Ticket_input.py` and `Ticket_read.py` are in the same directory.

## Operation

### Create a ticket

Run:

```powershell
py .\Ticket_input.py
```

Enter each requested field. Dates can use `DD-Mon-YY`, `DD-Mon-YYYY`, or
`YYYY-MM-DD`; the script stores dates in `YYYY-MM-DD` format.

Each ticket is appended to `tickets.json` with a unique eight-character ticket
ID. Example:

```json
{
  "ticket_id": "A1B2C3D4",
  "requested_by": "Alex",
  "requested_on": "2026-12-17",
  "email": "alex@example.com",
  "issue_headline": "Laptop will not start",
  "issue": "The laptop does not power on."
}
```

### Route tickets

Run:

```powershell
py .\Ticket_read.py
```

The router combines the issue headline and issue text, then searches for
department keywords:

- **IT:** computers, laptops, software, networks, printers, accounts, and
  related system issues
- **HR:** payroll, benefits, leave, recruitment, employee conduct, and related
  human resources issues
- **Facilities:** maintenance, plumbing, heating, cooling, building access,
  cleaning, and related facility issues

When a ticket gets a new or changed route, the script:

1. Adds `routed_to` to the ticket in `tickets.json`.
2. Appends a timestamped entry to `routing.log`.
3. Prints the ticket ID and destination in the terminal.

Tickets that already have the correct route are not logged or rewritten. Tickets
without a matching keyword are left unrouted.

## Troubleshooting

### `py` or `python` is not recognized

Install Python from the Microsoft Store or another trusted Python installer,
then reopen the terminal. For the Microsoft Store alias, disable the
`App execution aliases` entry if it points to the Store launcher instead of an
installed Python.

### An invalid date is rejected

Use an accepted format such as `07-Dec-17`, `07-Dec-2017`, or `2017-12-07`.
The date must be complete and valid.

### A ticket is routed to the wrong department

Check the words in the `issue_headline` and `issue` fields against the keyword
lists in `Ticket_read.py`. Adjust the ticket text or update the department
keywords if the routing rules need to change.

### A ticket is not routed

Confirm that `tickets.json` contains a JSON list and that each item is a JSON
object. Tickets are skipped if neither text field contains a recognized keyword.
The router leaves the `routed_to` field unchanged when no department matches.

### JSON file errors

The scripts expect `tickets.json` to contain:

```json
[]
```

or a list of ticket objects. Remove trailing commas and unquoted property names,
or restore a valid backup. Do not edit `tickets.json` while a script is writing
it.

### No new ticket routes

This is normal when every ticket already has the correct department. Unmatched
tickets will also show this message.
