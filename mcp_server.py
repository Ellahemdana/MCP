import sys
import os
import django
from fastmcp import FastMCP
from asgiref.sync import sync_to_async

# Ajouter le dossier parent du projet (mcp 3ia4/gestionconference) au PYTHONPATH
project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), "gestionconference"))
sys.path.append(project_root)

# Initialiser l'environnement Django
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "gestionconference.settings")
django.setup()

# Importer les modèles Django
from ConferenceApp.models import Conference
from SessionApp.models import Session

# Création du serveur MCP
mcp = FastMCP("Conference Assistant")

# mcp_server.py
@mcp.tool()
async def get_conference_details(name: str) -> str:
    """Get details of a specific conference by name."""
    @sync_to_async
    def _get_conference():
        try:
            return Conference.objects.get(name__icontains=name)
        except Conference.DoesNotExist:
            return None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE"

    conference = await _get_conference()
    if conference == "MULTIPLE":
        return f"Multiple conferences found matching '{name}'. Please be more specific."
    if not conference:
        return f"Conference '{name}' not found."

    return (
        f"Name: {conference.name}\n"
        f"Theme: {conference.get_theme_display()}\n"
        f"Location: {conference.location}\n"
        f"Dates: {conference.start_date} to {conference.end_date}\n"
        f"Description: {conference.description}"
    )
# mcp_server.py
@mcp.tool()
async def list_sessions(conference_name: str) -> str:
    """List sessions for a specific conference."""
    @sync_to_async
    def _get_sessions():
        try:
            conference = Conference.objects.get(name__icontains=conference_name)
            return list(conference.sessions.all()), conference
        except Conference.DoesNotExist:
            return None, None
        except Conference.MultipleObjectsReturned:
            return "MULTIPLE", None

    result, conference = await _get_sessions()
    if result == "MULTIPLE":
        return f"Multiple conferences found matching '{conference_name}'. Please be more specific."
    if conference is None:
        return f"Conference '{conference_name}' not found."

    sessions = result
    if not sessions:
        return f"No sessions found for conference '{conference.name}'."

    session_list = []
    for s in sessions:
        session_list.append(f"- {s.title} ({s.start_time} {s.end_time}) in {s.room}\n  Topic: {s.topic}")
    return "\n".join(session_list)
# mcp_server.py
@mcp.tool()
async def conferences_by_theme(theme: str) -> str:
    """Filter conferences by theme."""
    @sync_to_async
    def _get_by_theme():
        return list(Conference.objects.filter(theme__icontains=theme))

    conferences = await _get_by_theme()
    if not conferences:
        return f"No conferences found for theme '{theme}'."
    return "\n".join([f"{c.name} ({c.start_date} to {c.end_date})" for c in conferences])

@mcp.tool()
async def list_conferences() -> str:
    """Return a list of all conferences with basic info."""
    @sync_to_async
    def _get_all():
        return list(Conference.objects.all())

    conferences = await _get_all()
    if not conferences:
        return "No conferences found."

    lines = []
    for c in conferences:
        lines.append(
            f"{c.name} — {c.get_theme_display()} — {c.location} — {c.start_date} to {c.end_date}"
        )
    return "\n".join(lines)
