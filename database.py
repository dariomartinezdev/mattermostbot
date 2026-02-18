import psycopg2
from config import DB_CONFIG

def get_connection():
    return psycopg2.connect(**DB_CONFIG)

def reset_password(email):

    new_password = 'passwordreseteadabot'
    
    conn = get_connection()
    cur = conn.cursor()

    cur.execute(
        "UPDATE usuarios SET password=%s WHERE correo=%s",
        (new_password, email)
    )

    conn.commit()
    cur.close()
    conn.close()

    return new_password
