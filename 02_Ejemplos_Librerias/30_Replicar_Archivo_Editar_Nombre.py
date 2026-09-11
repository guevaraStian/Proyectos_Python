# 0) Recuerda primero descargar este archivo, luego descarga el lenguaje de programacion python
# https://www.python.org/downloads/
# python --version
# pip --version
# 1) Si estas en windows empieza por el paso 3, Si estas en linux crea el entorno en python
# python3 -m venv Entorno
# 2) Activarlo
# source Entorno/bin/activate
# 3) Instala las librerias
# pip install datetime pathlib
# 4) Ejecutar el software
# Python 30_Replicar_Archivo_Editar_Nombre.py

from datetime import datetime, timedelta
import shutil
from pathlib import Path

# Configuración inicial, donde se guarda el nombre del archivo a replicar y 
# las veces que se repetira el proceso
archivo_origen = Path("01_SEMANA_JARDIN_20260907.odt")
total_semanas = 35

# Con el siguiente if se valida si el archivo esta dentro de la carpeta donde esta este programa
if not archivo_origen.exists():
    raise FileNotFoundError(
        f" (-) El archivo base '{archivo_origen}' no existe en el directorio actual."
    )

# Se guarda la variable de fecha que esta dentro del nombre del archivo
# En un orden especifico
fecha_actual = datetime.strptime("20260907", "%Y%m%d")

# Con el siguiente for, se crean los archivos desde el 02 hasta el 35
for numero in range(2, total_semanas + 1):
    # Se guarda en una variable la fecha inicial con 7 dias despues
    fecha_actual += timedelta(days=7)

    # Se edita del nombre del software el numero del archivo y la fecha
    num_str = f"{numero:02d}"
    fecha_str = fecha_actual.strftime("%Y%m%d")

    # Se crea el siguiente nombre del archivo con los datos indicados
    nuevo_nombre = f"{num_str}_SEMANA_JARDIN_{fecha_str}.odt"

    # Se usa la libreria shutil para clonar el archivo con el siguiente nombre y
    # Se muestra en pantalla en que archivo va el proceso.
    shutil.copy2(archivo_origen, nuevo_nombre)
    print(f" (+) Creado: {nuevo_nombre}")

# Se muestra un texto final cuando se acaba el ciclo que ejecuta el proceso
print("\n (+)(+)(+) ¡Proceso completado con éxito!")