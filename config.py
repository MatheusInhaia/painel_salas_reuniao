import os

TENANT_ID = os.environ.get("TENANT_ID")
CLIENT_ID = os.environ.get("CLIENT_ID")
CLIENT_SECRET = os.environ.get("CLIENT_SECRET")


# Pega a string e transforma em lista
SALAS = os.environ.get("SALAS", "").split(",")

SALA_CORES = {
    "sinergia": "#14B8A6",
    "empatia": "#8B5CF6",
    "comprometimento": "#22C55E",
    "responsabilidade": "#EAB308",
    "convivencia": "#3B82F6",
    "coragem": "##F97316",
    "respeito": "#EC4899"
}

AUTHORITY = f"https://login.microsoftonline.com/{TENANT_ID}"
SCOPE = ["https://graph.microsoft.com/.default"]