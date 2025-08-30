import smtplib
import ssl
import time
from email.message import EmailMessage
import pandas as pd

# Configuración de la cuenta de Gmail
sender_email = "deeperlearning@cosmo.edu.co"
# Usa tu contraseña de aplicación de Gmail
password = "rnsq veoa fuji cpxa"

# Cargar la hoja con la información
archivo = 'Inmersiones_sencillo.xlsx'
hoja = pd.read_excel("Inmersiones_sencillo.xlsx", sheet_name="Inmersiones_seguimiento", header=0)

# Crear un contexto SSL seguro
context = ssl.create_default_context()

# Iterar sobre cada fila del archivo
for index, row in hoja.iterrows():
    nombre = row['Nombre']  # Columna B
    correo = row['Correo']       # Columna F

    if pd.isna(correo):
        print(f"Fila {index+2}: sin correo. Se omite.")
        continue

    # Construir el cuerpo personalizado del mensaje
    cuerpo = f"""\
Hola, {nombre}

En este correo queremos compartirte la información que debes tener en cuenta para facilitar la experiencia de aprendizaje que diseñaste para esta segunda edición de DL Latam.

Te contamos que tu Inmersión "{row['Titulo']}" se va a realizar de la siguiente manera:

● Día: viernes 30 de mayo de 2025.
● Hora: 8:30 a.m. a 1:00 p.m.
● Lugar: 
○ Salón: {row['Salón']}
○ Sede: {row['Sede']}
○ Observa aquí cómo será tu espacio: {row['Enlace espacio']}  
● Aforo máximo: {row['Aforo']} personas

Estos son los datos de las personas que te acompañarán en la Inmersión:

● Embajador/@ estudiantil
Nombre: {row['Embajador Nombre']}
Número de contacto: {row['Embajador Contacto']}

● Equipo Conecta
Nombre: {row['Conecta1 Nombre']}
Número de contacto: {row['Conecta1 Contacto']}

Estos son los materiales que solicitaste y que te entregaremos en el salón:

● Hojas de papel (x10 unidades): {row['Hojas']}
● Paquetes de notas adhesivas (x100 unidades): {row['Notas adhesivas']}
● Cajas de lápices (x12 unidades): {row['Lápices']}
● Cajas de marcadores (x12 unidades): {row['Marcadores']}
● Cajas de colores (x12 unidades): {row['Colores']}
● Cintas: {row['Cintas']}
● Tijeras: {row['Tijeras']}
● Sacapuntas: {row['Sacapuntas']}

Si tienes algún comentario o duda, nos puedes escribir a este correo o contactar directamente a tu mentor/@.

¡Nos vemos pronto!
"""

    # Crear el mensaje de correo
    msg = EmailMessage()
    msg['Subject'] = "Información clave para tu Inmersión - DL Latam 2025"
    msg['From'] = sender_email
    msg['To'] = correo
    msg.set_content(cuerpo)

    # Intentar enviar el correo con reintentos
    enviado = False
    intentos = 0
    while not enviado and intentos < 3:
        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465, context=context) as server:
                server.login(sender_email, password)
                server.send_message(msg)
            print(f"Correo enviado a {correo}.")
            enviado = True
        except Exception as e:
            intentos += 1
            print(f"Error al enviar correo a {correo} (intento {intentos}): {e}")
            time.sleep(30)  # espera antes de reintentar

    # Pausa entre correos para no saturar el servidor
    time.sleep(30)

print("Envío de correos completado.")
