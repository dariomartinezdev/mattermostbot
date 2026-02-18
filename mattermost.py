import requests
import json
from config import MATTERMOST_URL, BOT_TOKEN

headers = {
    "Authorization": f"Bearer {BOT_TOKEN}"
}

def send_message(channel_id, message):

    url = f"{MATTERMOST_URL}/api/v4/posts"

    data = {
        "channel_id": channel_id,
        "message": message
    }

    requests.post(url, json=data, headers=headers)


def get_user_email(user_id):

    url = f"{MATTERMOST_URL}/api/v4/users/{user_id}"
    
    print(f"DEBUG: Consultando URL: {url}")
    print(f"DEBUG: Headers: {headers}")

    response = requests.get(url, headers=headers)
    
    print(f"DEBUG: Status Code: {response.status_code}")
    print(f"DEBUG: Response Content: {response.text[:200]}")  # Primeros 200 caracteres

    if response.status_code != 200:
        raise Exception(f"No se pudo obtener usuario. Status: {response.status_code}, Response: {response.text}")
    
    # Verificar que la respuesta tenga contenido
    if not response.text or response.text.strip() == "":
        raise Exception("La respuesta del servidor está vacía")

    try:
        user = response.json()
    except json.JSONDecodeError as e:
        raise Exception(f"Error al parsear JSON. Response: {response.text[:500]}") from e

    return user.get("email", "")
