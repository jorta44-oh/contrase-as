import pandas as pd
from argon2 import PasswordHasher
import random
import string

# Conjuntos de caracteres para generar el random de la contraseña
mayus = string.ascii_uppercase
minus = string.ascii_lowercase
numeros = string.digits
#especiales = "#$%&,.:;{}[]"

def generar_password():
    # Asegurar al menos 1 de cada tipo
    password = [
        random.choice(mayus),
        random.choice(minus),
        random.choice(numeros),
        # random.choice(especiales)
    ]
    # Completar hasta 10 caracteres
    todos = mayus + minus + numeros #+ especiales
    password += random.choices(todos, k=7)  # total = 10
    random.shuffle(password)
    return ''.join(password)

# =========================
# CONFIGURACIÓN ARGON2
# =========================
ph = PasswordHasher(
    time_cost=3,
    memory_cost=65536,
    parallelism=4
)

# =========================
# LISTA DE USUARIOS  se puede ingresar un conjunto de correos o solo uno
# =========================
users = ['correo@email.com'
]

# =========================
# CONTENEDORES
# =========================
sql_lines = []
report = []

# =========================
# PROCESO MASIVO
# =========================
for user in users:
    # Generar contraseña aleatoria
    password_temporal = generar_password()
    # Hashear con Argon2
    hash_password = ph.hash(password_temporal)
#- depende de los parametros de la bD
    sql = f"""
UPDATE seguridad.usuario
SET contrasenia = '{hash_password}',
    fecha_cambio_contrasenia = NULL,
    intentos_fallidos = 0,
    bloqueado = false,
    estatus = 'ACTIVO',
    usuario_actualiza = 'cadmin'
WHERE usuario = '{user}';
"""
    sql_lines.append(sql)

    report.append({
        "usuario": user,
        "password_temporal": password_temporal
    })

# =========================
# GUARDAR ARCHIVO SQL
# =========================
with open("reset_usuarios.sql", "w", encoding="utf-8") as f:
    f.write("\n".join(sql_lines))

# =========================
# EXCEL PARA ENTREGA
# =========================
df = pd.DataFrame(report)
df.to_excel("credenciales_usuarios.xlsx", index=False)

print("✔ Proceso completado:")
print(" - reset_usuarios.sql")
print(" - credenciales_usuarios.xlsx")
