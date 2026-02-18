# 🤖 Bot Mattermost - Reset de Contraseñas

Bot para Mattermost que permite resetear contraseñas de usuarios mediante autenticación MFA por email.

## Flujo de uso

1. Un administrador escribe `!reset <email>` en el canal
2. El bot envía un código MFA al email del administrador
3. El administrador escribe `!verify <código>` para confirmar
4. El bot resetea la contraseña en la base de datos y notifica en el canal

## Requisitos

- Python 3.8+
- PostgreSQL
- Servidor Mattermost con un bot configurado
- Cuenta SMTP (Gmail u otro)

## Instalación

```bash
# 1. Clonar el repositorio
git clone https://github.com/dariomartinezdev/mattermostbot
cd botmattermost

# 2. Crear entorno virtual
python -m venv env
env\Scripts\activate  # Windows
# source env/bin/activate  # Linux/Mac

# 3. Instalar dependencias
pip install -r requirements.txt

# 4. Configurar variables de entorno
copy .env.example .env
# Editar .env con tus credenciales reales

# 5. Ejecutar el bot
python bot.py
```

## Comandos disponibles

| Comando | Descripción |
|---------|-------------|
| `!reset <email>` | Solicita reset de contraseña para el email indicado |
| `!verify <código>` | Confirma el reset con el código MFA recibido por email |

## Estructura del proyecto

```
botmattermost/
├── bot.py           # Punto de entrada, lógica de comandos
├── mattermost.py    # Comunicación con la API de Mattermost
├── mfa.py           # Generación y validación de códigos MFA
├── database.py      # Operaciones con la base de datos
├── email_service.py # Envío de emails
├── config.py        # Carga de configuración desde .env
├── .env.example     # Plantilla de variables de entorno
└── requirements.txt # Dependencias del proyecto
```

## Variables de entorno

Ver `.env.example` para la lista completa de variables requeridas.
