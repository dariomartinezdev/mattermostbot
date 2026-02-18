import websocket
import json

from config import MATTERMOST_WS, BOT_TOKEN
from mattermost import send_message, get_user_email
from mfa import generate_code, validate_code
from database import reset_password
from email_service import send_mfa_email


def on_message(ws, message):

    try:
        event = json.loads(message)

        if event.get("event") != "posted":
            return

        post = json.loads(event["data"]["post"])

        user_id = post["user_id"]
        channel_id = post["channel_id"]
        text = post["message"].strip()

        print("Mensaje recibido:", text)

        # Comando para solicitar reset de contraseña
        if text.startswith("!reset"):

            parts = text.split()

            if len(parts) < 2:
                send_message(channel_id, "❌ Formato incorrecto. Usa: !reset <email>")
                return

            target_email = parts[1]

            # obtener email del usuario que ejecuta comando
            requester_email = get_user_email(user_id)

            print("Solicitado por:", requester_email)

            code = generate_code(user_id, target_email)

            send_mfa_email(requester_email, code)

            send_message(
                channel_id,
                f"✅ Código MFA enviado a {requester_email}\n\nPara completar el reset, usa: `!verify <código>`"
            )

        # Comando para verificar código MFA y ejecutar reset
        elif text.startswith("!verify"):

            parts = text.split()

            if len(parts) < 2:
                send_message(channel_id, "❌ Formato incorrecto. Usa: !verify <código>")
                return

            code = parts[1]

            # Validar el código MFA
            is_valid, target_email = validate_code(user_id, code)

            if not is_valid:
                send_message(
                    channel_id,
                    "❌ Código inválido o expirado. Solicita un nuevo código con `!reset <email>`"
                )
                return

            # Ejecutar el reset de contraseña
            try:
                new_password = reset_password(target_email)
                
                print(f"✅ Contraseña reseteada para: {target_email}")

                send_message(
                    channel_id,
                    f"✅ **Contraseña reseteada exitosamente**\n\n"
                    f"📧 Email: `{target_email}`\n"
                    f"🔑 Nueva contraseña: `{new_password}`\n\n"
                    f"⚠️ Por favor, cambia esta contraseña después de iniciar sesión."
                )

            except Exception as db_error:
                print(f"ERROR en reset de contraseña: {db_error}")
                send_message(
                    channel_id,
                    f"❌ Error al resetear la contraseña: {str(db_error)}"
                )

    except Exception as e:
        print("ERROR GENERAL:", e)


def on_open(ws):
    print("Bot conectado")


def run():

    ws = websocket.WebSocketApp(
    MATTERMOST_WS,
    header=[f"Authorization: Bearer {BOT_TOKEN}"],
    on_message=on_message,
    on_open=on_open
)
    ws.run_forever()


if __name__ == "__main__":
    run()
