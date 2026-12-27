"""LangChain tools backed by the mock IT helpdesk database."""

import re

from langchain_core.tools import tool

from data import SERVICES, SOLUTIONS, TICKETS


def _normalize(text: str) -> str:
    """Lowercase and strip spaces/hyphens for flexible key matching."""
    return re.sub(r"[\s\-_]+", "", text.strip().lower())


@tool
def search_solution(issue: str) -> str:
    """Search troubleshooting instructions for a common IT issue (e.g., vpn, wifi, outlook, password, laptop)."""
    query = issue.strip().lower()
    if not query:
        return "Please describe the IT issue you need help with."

    normalized_query = _normalize(query)

    for key, solution in SOLUTIONS.items():
        norm_key = _normalize(key)
        if norm_key in normalized_query or normalized_query in norm_key:
            return f"Troubleshooting steps for '{key}' (simulated data):\n{solution}"

    available = ", ".join(SOLUTIONS.keys())
    return (
        f"No troubleshooting guide found for '{issue}' (simulated data). "
        f"Available topics: {available}."
    )


@tool
def create_ticket(issue: str) -> str:
    """Create a simulated IT support ticket for the given issue description."""
    description = issue.strip()
    if not description:
        return "Cannot create a ticket without an issue description."

    existing_numbers = []
    for ticket_id in TICKETS.keys():
        match = ticket_id.split("INC")[-1]
        if match:
            existing_numbers.append(int(match))
    next_number = max(existing_numbers, default=1000) + 1
    ticket_id = f"INC{next_number}"

    TICKETS[ticket_id] = {
        "issue": description,
        "status": "Open",
    }

    return (
        f"Created simulated ticket {ticket_id} with status 'Open' "
        f"for issue: '{description}'."
    )


@tool
def get_ticket_status(ticket_id: str) -> str:
    """Retrieve the current status of an existing IT support ticket by its ticket ID (e.g., INC1001)."""
    normalized_id = ticket_id.strip().upper()
    if not normalized_id:
        return "Please provide a ticket ID (for example, INC1001)."

    ticket = TICKETS.get(normalized_id)
    if ticket is None:
        return f"Ticket '{normalized_id}' was not found (simulated data)."

    return (
        f"Ticket {normalized_id} (simulated data) — "
        f"Status: {ticket['status']} | Issue: {ticket['issue']}"
    )


@tool
def check_service_status(service: str) -> str:
    """Check the simulated availability status of an IT service (e.g., vpn, wifi, outlook, teams)."""
    query = service.strip()
    if not query:
        return "Please specify which IT service you want to check."

    normalized_query = _normalize(query)

    for key, status in SERVICES.items():
        norm_key = _normalize(key)
        if norm_key == normalized_query or norm_key in normalized_query or normalized_query in norm_key:
            return f"Service '{key}' status (simulated data): {status}."

    available = ", ".join(SERVICES.keys())
    return (
        f"Service '{service}' was not found (simulated data). "
        f"Monitored services: {available}."
    )


tools = [
    search_solution,
    create_ticket,
    get_ticket_status,
    check_service_status,
]
