import msal
from config import CLIENT_ID, CLIENT_SECRET, AUTHORITY, SCOPE

def get_access_token():
    app_msal = msal.ConfidentialClientApplication(
        CLIENT_ID,
        authority=AUTHORITY,
        client_credential=CLIENT_SECRET,
    )
    token_response = app_msal.acquire_token_for_client(scopes=SCOPE)
    access_token = token_response.get("access_token")

    if not access_token:
        raise Exception("Erro na autenticação")

    return access_token