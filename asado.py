# Esto es un ejemplo mental, no código para copiar
import os

participantes = []
compras = [
    
]

def precio_total(compras):
    total=0
    for p in compras:
        total=total+p['precio']
    return total

def dividir_por_participantes(participantes,compras):
    
    num=len(participantes)
    if num==0:
        return 0.0
    resultado=precio_total(compras)/num
    return resultado

def balance(participantes,compras):
    total_por_persona=dividir_por_participantes(participantes,compras)
    balances={}
    for personas in participantes:
        gasto_persona=0
        for compra in compras:
            if compra['quien']==personas:
                gasto_persona=gasto_persona+compra['precio']

        balance_persona=gasto_persona-total_por_persona
        balances[personas]=balance_persona
    
    return balances

bal=balance(participantes,compras)

#=================acá voy a crear una función para detectar quien debe pagar a quien======================
def quien_quien(participantes,compras):
    bal=balance(participantes,compras)
    if not bal:
        return [],[]
    acreedores=[]
    deudor=[]
    for nombre, valor in bal.items():
        
        if valor>0:
            acreedores.append({"nombre": nombre, "valor": valor})
        else:
            deudor.append({"nombre": nombre, "valor": valor})
    deudores_ordenados = sorted(deudor, key=lambda p: p["valor"])
    acreedores_ordenados = sorted(acreedores, key=lambda p: p["valor"])
    
    if not deudores_ordenados or not acreedores_ordenados:
        return deudores_ordenados, acreedores_ordenados
    
    resultados = []
    
    while len(deudores_ordenados)>0:

        #deudor = deudores_ordenados.pop()
        #acreedor = acreedores_ordenados.pop()
        deudor = deudores_ordenados[0]
        acreedor = acreedores_ordenados[0]
        
        # Calculamos cuánto dinero se van a pasar (usamos abs porque las deudas son negativas)
        pago = min(abs(deudor["valor"]), acreedor["valor"])
        
        #acreedores_ordenados[i]["nombre"]+deudores_ordenados[i]["nombre"]
        
        print(f'{deudores_ordenados[0]["nombre"]} le debe pagar a {acreedores_ordenados[0]["nombre"]}')

        deudor["valor"] += pago
        acreedor["valor"] -= pago

        if deudor['valor']>=-0.01:
            deudores_ordenados.pop(0)
        if acreedor['valor']<=0.01:
            acreedores_ordenados.pop(0)
    
    return deudores_ordenados,acreedores_ordenados

def registrar_pago(deudor,acredor):
    participantes[deudor]

def agregar_participante(nombre):
    if not nombre:
        return False
    if nombre in participantes:
        return False

    participantes.append(nombre)
    return True
    
def agregar_gasto(quien, concepto, monto):
    if quien in participantes:
        if concepto != "":
            if monto >=0:
                compras.append( {"quien": quien, "item": concepto, "precio": monto})
                
                return True
    return False

def limpiar_pantalla():
    # 'cls' es el comando de Windows para borrar la terminal. 
    # 'clear' es el que usan Mac y Linux. Con esto te asegurás que ande en cualquier lado.
    os.system('cls' if os.name == 'nt' else 'clear')

def menu():
    while True:
        limpiar_pantalla()

        print("\n" + "="*30)
        print(" ⚽ ORGANIZADOR DEL MUNDIAL ⚽")
        print("="*30)
        print("1. Agregar amigo")
        print("2. Registrar un gasto")
        print("3. Ver balances individuales")
        print("4. Ver quién le debe a quién (Cuentas Claras)")
        print("5. Salir")
        print("="*30)
        
        opcion = input("Elegí una opción (1-5): ")
        
        if opcion == "1":
            nombre = input("Ingresá el nombre de tu amigo: ").strip()
            if agregar_participante(nombre):
                print(f"✅ {nombre} fue agregado con éxito.")
            else:
                print("❌ El nombre está vacío o ya existe en el grupo.")
            input("\nPresioná Enter para continuar...")
        elif opcion == "2":
            if not participantes:
                print("❌ Primero tenés que agregar amigos.")
                continue
            print("\nAmigos disponibles:", ", ".join(participantes))
            quien = input("¿Quién pagó?: ").strip()
            concepto = input("¿Qué compró? (Ej: Asado): ").strip()
            try:
                monto = float(input("¿Cuánto gastó?: $"))
                if agregar_gasto(quien, concepto, monto):
                    print("✅ Gasto registrado con éxito.")
                else:
                    print("❌ Error: El nombre no existe o los datos son inválidos.")
            except ValueError:
                print("❌ Error: El monto debe ser un número.")
            input("\nPresioná Enter para continuar...")  
        elif opcion == "3":
            if not compras:
                print("❌ Todavía no hay gastos registrados.")
                continue
            bal_actual = balance(participantes, compras)
            print(f"\n💰 Total gastado en el encuentro: ${precio_total(compras):.2f}")
            print(f"👥 Cada uno debería poner: ${dividir_por_participantes(participantes, compras):.2f}\n")
            for nombre, valor in bal_actual.items():
                if valor > 0:
                    print(f"  😊 {nombre} tiene un saldo a favor de: ${valor:.2f}")
                elif valor < 0:
                    print(f"  😔 {nombre} debe: ${abs(valor):.2f}")
                else:
                    print(f"  😐 {nombre} está al día.")
            input("\nPresioná Enter para continuar...")        
        elif opcion == "4":
            if not compras:
                print("❌ Todavía no hay gastos registrados.")
                continue
            print("\n💸 REPARTO DE DEUDAS OPTIMIZADO:")
            quien_quien(participantes, compras)
            input("\nPresioná Enter para continuar...")
        elif opcion == "5":
            print("\n¡Gracias por usar el organizador! Chau. ⚽")
            break
        else:
            print("❌ Opción inválida. Poné un número del 1 al 5.")

# Esto le dice a Python que si ejecutás este archivo directamente, arranque el menú
if __name__ == "__main__":
    menu()