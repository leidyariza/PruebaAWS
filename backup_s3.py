import boto3
import os
from datetime import datetime
from pathlib import Path

CARPETA_LOCAL = "./carpeta_lab"
BUCKET_S3     = "backup-lab-leidyariza-2025"  # ← cambia esto

def hacer_backup(carpeta_local, bucket_s3):
    s3 = boto3.client('s3')
    fecha_hoy = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    carpeta_destino = f"backup_{fecha_hoy}"

    print(f"📦 Iniciando backup hacia: s3://{bucket_s3}/{carpeta_destino}/")

    carpeta = Path(carpeta_local)
    if not carpeta.exists():
        print(f"❌ La carpeta '{carpeta_local}' no existe.")
        return

    archivos = [a for a in carpeta.rglob("*") if a.is_file()]

    if not archivos:
        print("⚠️ No se encontraron archivos.")
        return

    print(f"🔍 Se encontraron {len(archivos)} archivo(s).\n")

    subidos, errores = 0, 0
    for archivo in archivos:
        ruta_relativa = archivo.relative_to(carpeta_local)
        clave_s3 = f"{carpeta_destino}/{ruta_relativa}"
        try:
            s3.upload_file(str(archivo), bucket_s3, clave_s3)
            print(f"  ✅ Subido: {ruta_relativa}")
            subidos += 1
        except Exception as e:
            print(f"  ❌ Error: {ruta_relativa}: {e}")
            errores += 1

    print(f"\n📊 Backup finalizado:")
    print(f"   ✅ Subidos : {subidos}")
    print(f"   ❌ Errores : {errores}")
    print(f"   📁 Destino : s3://{bucket_s3}/{carpeta_destino}/")

if __name__ == "__main__":
    hacer_backup(CARPETA_LOCAL, BUCKET_S3)
