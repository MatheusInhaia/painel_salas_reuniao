import os
import pandas as pd
import requests
from dotenv import load_dotenv
from config import SALAS, CLIENT_ID, TENANT_ID, CLIENT_SECRET, AUTHORITY, SCOPE, SALA_CORES
from datetime import datetime
from utils.make_dash_id import make_dash_id


def get_access_token():
    import msal

    app = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET
    )
    result = app.acquire_token_for_client(scopes=SCOPE)
    if "access_token" in result:
        return result["access_token"]
    else:
        raise Exception("Erro ao obter token: " + str(result.get("error_description")))

def get_events_for_room(access_token, room_email, start=None, end=None):
    """Busca eventos do Microsoft Graph para a sala"""
    url = f"https://graph.microsoft.com/v1.0/users/{room_email}/calendarview"
    headers = {"Authorization": f"Bearer {access_token}"}

    if start is None:
        start = datetime.now()
    if end is None:
        from datetime import timedelta
        end = start + timedelta(days=1)

    params = {
        "startDateTime": start.isoformat(),
        "endDateTime": end.isoformat(),
        "$orderby": "start/dateTime",
    }

    r = requests.get(url, headers=headers, params=params)
    r.raise_for_status()
    return r.json().get("value", [])

def get_salas_events(start=None, end=None):
    """
    Retorna DataFrame com eventos de todas as salas
    """
    access_token = get_access_token()
    rows = []

    for sala in SALAS:
        events = get_events_for_room(access_token, sala, start=start, end=end)
        cor_sala = SALA_CORES.get(make_dash_id(sala), "#999999")
        if events:
            for ev in events:
                rows.append({
                    "Sala": sala,
                    "Status": "Ocupado",
                    "Próximo Evento": ev.get("subject", "Evento"),
                    "Início Evento": pd.to_datetime(ev["start"]["dateTime"]).tz_localize('UTC').tz_convert('America/Sao_Paulo'),
                    "Fim Evento": pd.to_datetime(ev["end"]["dateTime"]).tz_localize('UTC').tz_convert('America/Sao_Paulo'),
                    "Cor": cor_sala
                })
        else:
            rows.append({
                "Sala": sala,
                "Status": "Livre",
                "Próximo Evento": "",
                "Início Evento": None,
                "Fim Evento": None,
                "Cor": cor_sala
            })

    return pd.DataFrame(rows)