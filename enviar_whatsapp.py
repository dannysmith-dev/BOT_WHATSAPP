import pandas as pd
import pywhatkit
import time
import random

# 1. NOMBRE DE TU ARCHIVO EXCEL (guárdalo en esta misma carpeta)
archivo_excel = "contactos.xlsx"

# Lee tu tabla local
df = pd.read_excel(archivo_excel, dtype=str)

for index, fila in df.iterrows():
    nombre = str(fila["Nombre"]).strip()
    telefono = str(fila["Telefono"]).replace(" ", "").replace("-", "").strip()

    # Agrega el código de Perú (+51) si no lo tiene
    if not telefono.startswith("+"):
        if telefono.startswith("51") and len(telefono) == 11:
            telefono = "+" + telefono
        else:
            telefono = "+51" + telefono

    # 2. EDITA TU MENSAJE AQUÍ
    mensaje = f"Hola {nombre}, soy........ Me gustaría comunicarme contigo."

    print(f"Enviando a {nombre} ({telefono})...")

    # Abre WhatsApp Web, escribe y envía
    pywhatkit.sendwhatmsg_instantly(
        phone_no=telefono,
        message=mensaje,
        wait_time=15,      # Espera 15 seg a que cargue el chat
        tab_close=True,    # Cierra la pestaña al terminar
        close_time=3       # Espera 3 seg antes de cerrar
    )

    # Pausa aleatoria entre mensajes para cuidar el número
    pausa = random.randint(10, 20)
    print(f"Esperando {pausa} segundos para el siguiente...")
    time.sleep(pausa)

print("¡Listo! Todos los mensajes fueron enviados.")