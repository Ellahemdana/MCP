from mcp.server.fastmcp import FastMCP
import os
import json
import sys
sys.stdout.reconfigure(encoding='utf-8')

FLIGHTS_PATH = os.path.join(os.path.dirname(__file__), "flights.json")
mcp = FastMCP(name="Aéroport Info")

def _load_flights():
    """Charge la liste des vols depuis le fichier flights.json"""
    with open(FLIGHTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f).get("flights", [])

@mcp.tool()
def find_flight(flight_number: str) -> str:
    """Trouve un vol par son numéro (ex: AF1234)"""
    flights = _load_flights()
    for flight in flights:
        if flight.get("flight_number", "").upper() == flight_number.upper():
            return (f"Vol {flight['flight_number']} ({flight['airline']}) "
                    f"{flight['departure_city']} → {flight['arrival_city']} "
                    f"Départ {flight['departure_time']} | Arrivée : {flight['arrival_time']} "
                    f"Statut: {flight['status']}")
    return f"Vol {flight_number} non trouvé aujourd'hui."

@mcp.tool()
def flights_to(destination: str) -> str:
    """Liste tous les vols à destination d'une ville aujourd'hui."""
    flights = _load_flights()
    matches = [f for f in flights if destination.lower() in f["arrival_city"].lower()]
    if not matches:
        return f"Aucun vol trouvé vers {destination.title()} aujourd'hui."
    result = f"Vols vers {destination.title()} ({len(matches)} trouvé(s)) :\n\n"
    for f in matches:
        result += f"• {f['flight_number']} ({f['airline']}) → {f['arrival_city']} à {f['arrival_time']} - {f['status']}\n"
    return result.strip()

@mcp.tool()
def flights_by_status(status: str) -> str:
    """Retourne tous les vols ayant le statut spécifié"""
    flights = _load_flights()
    matches = [f for f in flights if f["status"].lower() == status.lower()]
    if not matches:
        return f"Aucun vol avec le statut '{status}' aujourd'hui."
    result = f"Vols avec le statut '{status}' ({len(matches)} trouvé(s)) :\n\n"
    for f in matches:
        result += f"• {f['flight_number']} ({f['airline']}) → {f['arrival_city']} à {f['arrival_time']}\n"
    return result.strip()

@mcp.tool()
def departure_from(city: str) -> str:
    """Liste les vols partant d'une ville spécifique"""
    flights = _load_flights()
    matches = [f for f in flights if city.lower() in f["departure_city"].lower()]
    if not matches:
        return f"Aucun vol au départ de {city.title()} aujourd'hui."
    result = f"Vols au départ de {city.title()} ({len(matches)} trouvé(s)) :\n\n"
    for f in matches:
        result += f"• {f['flight_number']} ({f['airline']}) → {f['arrival_city']} à {f['arrival_time']}\n"
    return result.strip()
