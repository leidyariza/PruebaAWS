import boto3

# ─── CONFIGURACIÓN ───────────────────────────────────────
REGION = "us-west-2"  # ← cambia si usas otra región
# ─────────────────────────────────────────────────────────

def listar_instancias():
    ec2 = boto3.client('ec2', region_name=REGION)

    print("🖥️  Monitoreo de Instancias EC2")
    print("=" * 55)

    respuesta = ec2.describe_instances()
    instancias = []

    for reserva in respuesta['Reservations']:
        for instancia in reserva['Instances']:
            instancias.append(instancia)

    if not instancias:
        print("⚠️  No se encontraron instancias EC2.")
        return

    print(f"🔍 Se encontraron {len(instancias)} instancia(s).\n")

    for instancia in instancias:
        instance_id  = instancia['InstanceId']
        estado       = instancia['State']['Name']
        tipo         = instancia['InstanceType']
        ip_publica   = instancia.get('PublicIpAddress', 'Sin IP pública')

        # Ícono según el estado
        if estado == 'running':
            icono = "🟢"
        elif estado == 'stopped':
            icono = "🔴"
        else:
            icono = "🟡"

        print(f"{icono} Instance ID  : {instance_id}")
        print(f"   Estado       : {estado}")
        print(f"   Tipo         : {tipo}")
        print(f"   IP Pública   : {ip_publica}")
        print("-" * 55)

if __name__ == "__main__":
    listar_instancias()
