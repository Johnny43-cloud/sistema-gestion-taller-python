import json
import unicodedata
import math
import os 

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

ARCHIVO = os.path.join(BASE_DIR, "ordenes_taller.json")

def cargar_ordenes():
    try:
        with open(ARCHIVO,"r",encoding="utf-8") as f:
            datos = json.load(f)
            if isinstance(datos, list):
                claves_obligatorias = ("cliente", "tipo", "equipo", "diagnostico", "costo_repuestos", "costo_mano_obra", "estado")
                ordenes_validas = []
                for item in datos:
                    if isinstance(item, dict) and all (clave in item for clave in claves_obligatorias):
                        ordenes_validas.append(item)
                    else:
                        print("Aviso: Se omitió un registro incompleto en el archivo")
                return ordenes_validas
            else:
                return []
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Aviso: El archivo de órdenes esta dañado. Se iniciara una lista nueva")
        return []

def guardar_ordenes(ordenes):
    try:
        with open(ARCHIVO,"w",encoding="utf-8") as f:
            json.dump(ordenes, f, indent=4, ensure_ascii=False)
    except OSError:
        print("Error: No se pudieron guardar las ordenes en el archivo")

def pedir_texto(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto == "":
            print("El campo no puede estar vacío")
        else:
            return texto

def pedir_texto_letras(mensaje):
    while True:
        texto = input(mensaje).strip()
        if texto == "" or len(texto) < 3:
            print("Error: Debe escribir una descripción válida (mínimo 3 caracteres)")
        elif texto.isdigit():
            print("Error: No se permiten solo números, escriba la falla o equipo")
        else:
            return texto    

def pedir_nombre_cliente(mensaje):
    while True:
        texto = input(mensaje).strip()
        solo_letras = True
        for caracter in texto:
            if not (caracter.isalpha() or caracter == " "):
                solo_letras = False
                break
        if texto == "" or len(texto) < 3:
            print("Error: El nombre debe tener al menos 3 letras")
        elif not solo_letras:
            print("Error: El nombre solo puede contener letras y espacios")
        else:
            return texto.title()

def pedir_float_positivo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if math.isfinite(valor) and valor > 0:
                return valor 
            else:
                print("El monto debe ser mayor a 0")
        except ValueError:
            print("⚠️Error⚠️: Ingrese una cantidad válida")

def pedir_float_no_negativo(mensaje):
    while True:
        try:
            valor = float(input(mensaje))
            if math.isfinite(valor) and valor >= 0:
                return valor 
            else:
                print("El monto no puede ser negativo (0 o más)")
        except ValueError:
            print("⚠️Error⚠️: Ingrese un número válido")

def pedir_tipo_servicio():
    while True:
        print("\n1. PC")
        print("2. Vehículo")
        opcion = input("Elige una opcion (1-2):\n").strip()
        if opcion == "1":
            return "PC"
        elif opcion == "2":
            return "Vehículo"
        else:
            print("⚠️ Opción inválida. Elige 1 para PC y 2 para Vehículo ")
            
def quitar_tildes(texto):
    texto_nfd = unicodedata.normalize("NFD", texto)
    resultado = ""
    for caracter in texto_nfd:
        if unicodedata.category(caracter) != "Mn":
            resultado += caracter
    return resultado.lower()
          
def main():          
	ordenes = cargar_ordenes()
	
	while True:
	    print("\n1. Registrar nueva orden")
	    print("2. Listar órdenes")
	    print("3. Actualizar estado de orden")
	    print("4. Editar costos de orden abierta")
	    print("5. Buscar orden por cliente")
	    print("6. Reportes del taller")
	    print("7. Eliminar orden")
	    print("8. Salir")
	    opcion = input("Elige una opcion (1-8):\n").strip()
	
	    if opcion == "1":
	        cliente = pedir_nombre_cliente("Ingrese el nombre del cliente:\n")
	        tipo = pedir_tipo_servicio()
	        equipo = pedir_texto_letras("Ingrese el equipo o vehículo (ej: Laptop ASUS / Chevrolet salir):\n")
	        cancelar_registro = False
	        for orden in ordenes:
	            if orden["estado"] != "entregado" and quitar_tildes(orden["cliente"]) == quitar_tildes(cliente) and quitar_tildes(orden["equipo"]) == quitar_tildes(equipo):
	                print("Ya existe una orden con ese cliente y equipo")
	                confirmar = input("¿Deseas registrarla de todas formas? (s/n):\n").strip().lower()
	                if confirmar != "s":
	                    cancelar_registro = True
	                break
	        if cancelar_registro:          
	            print("Registro cancelado")
	            continue            
	        diagnostico = pedir_texto_letras("Ingrese el diagnostico o falla reportada:\n")
	        costo_repuestos = pedir_float_no_negativo("Ingrese el costo de repuestos ($):\n")
	        costo_mano_obra = pedir_float_positivo("Ingrese el costo de mano de obra ($):\n")
	        item = {"cliente":cliente, "tipo":tipo, "equipo":equipo, "diagnostico": diagnostico, "costo_repuestos": costo_repuestos, "costo_mano_obra":costo_mano_obra, "estado":"pendiente"}
	        ordenes.append(item)
	        guardar_ordenes(ordenes)
	        print("La orden se ha guardado exitosamente en el sistema")
	
	    elif opcion == "2":
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajo registradas")
	        else:
	            for i, orden in enumerate(ordenes, start=1):
	                total = orden["costo_repuestos"] + orden["costo_mano_obra"]
	                print(f"{i}. {orden['estado']} | cliente:{orden['cliente']} |tipo: {orden['tipo']} | equipo: {orden['equipo']} | diagnostico: {orden['diagnostico']} |costo_repuestos: ${orden['costo_repuestos']:.2f} |costo_mano_obra: ${orden['costo_mano_obra']:.2f}")
	                print(f"Total: ${total:.2f}")
	    elif opcion == "3":
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajo registradas")
	        else:
	            for i, orden in enumerate(ordenes, start=1):
	                print(f"{i}. {orden['estado']} |{orden['cliente']} |{orden['tipo']} |{orden['equipo']} |{orden['diagnostico']} |${orden['costo_repuestos']:.2f} |${orden['costo_mano_obra']:.2f}") 
	            try:
	                num = int(input("Ingrese el número de la orden a elegir:\n"))
	                if 1 <= num <= len(ordenes):
	                    if ordenes[num - 1]["estado"] == "entregado":
	                        print("Esta orden ya fue entregada y no puede cambiar de estado")
	                    else:
	                        print("Opcion 1:pendiente | opcion 2:en proceso | opcion 3:entregado")
	                        nuevo = input("Elige una opcion (1-3):\n").strip()
	                        if nuevo == "1":
	                            ordenes[num - 1]["estado"] = "pendiente"
	                            guardar_ordenes(ordenes)
	                            print("Se ha guardado el cambio")
	                        elif nuevo == "2":
	                            ordenes[num - 1]["estado"] = "en proceso"
	                            guardar_ordenes(ordenes)
	                            print("Se ha guardado el cambio")
	                        elif nuevo == "3":
	                            ordenes[num - 1]["estado"] = "entregado"
	                            guardar_ordenes(ordenes)
	                            print("Se ha guardado el cambio")
	                        else:
	                            print("Opcion de estado inválida")
	                else:
	                    print("Numero de orden fuera de rango")
	            except ValueError:
	                print("⚠️Error⚠️: Debes ingresar un número entero válido")
	
	    elif opcion == "4":
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajo registradas")
	        else:
	            for i, orden in enumerate(ordenes, start=1):
	                print(f"{i}. {orden['estado']} |{orden['cliente']} |{orden['tipo']} |{orden['equipo']} |{orden['diagnostico']} |${orden['costo_repuestos']:.2f} |${orden['costo_mano_obra']:.2f}") 
	            try:
	                num = int(input("Ingrese el número de la orden a elegir:\n"))
	                if 1 <= num <= len(ordenes):
	                    orden = ordenes[num - 1]
	                    if orden["estado"] == "entregado": 
	                        print("Esta orden ya fue entregada y cerrada: no se pueden editar sus costos")
	                    else:
	                        print("1. Editar costo de repuesto")
	                        print("2. Editar costo de mano de obra")
	                        print("3. Editar ambos")
	                        sub_opcion = input("Elige una opcion (1-3):\n").strip()
	                        if sub_opcion == "1":
	                            nuevo_repuesto = pedir_float_no_negativo("Nuevo costo de repuesto ($0 si no aplica):\n")
	                            orden["costo_repuestos"] = nuevo_repuesto
	                            guardar_ordenes(ordenes)
	                            print("Costo de repuestos actualizado correctamente")
	                        elif sub_opcion == "2":
	                            costo_mano_obra = pedir_float_positivo("Nuevo costo de mano de obra:\n")
	                            orden["costo_mano_obra"] = costo_mano_obra
	                            guardar_ordenes(ordenes)
	                            print("Costo de mano de obra actualizado correctamente")
	                        elif sub_opcion == "3":
	                            nuevo_repuesto = pedir_float_no_negativo("Nuevo costo de repuesto ($0 si no aplica):\n")
	                            costo_mano_obra = pedir_float_positivo("Nuevo costo de mano de obra:\n")
	                            orden["costo_repuestos"] = nuevo_repuesto
	                            orden["costo_mano_obra"] = costo_mano_obra
	                            guardar_ordenes(ordenes)
	                            print("Costos actualizados correctamente")            
	                        else:
	                            print("Opcion inválida. No se registraron cambios")
	                else:
	                    print("Numero fuera de rango")
	            except ValueError:
	                print("Error: Entrada inválida. Debes ingresar un número")
	    elif opcion == "5":
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajos registradas")
	        else:
	            busqueda = quitar_tildes(pedir_texto("Ingresa el nombre del cliente a buscar:\n"))
	            encontrado = False
	            for i, orden in enumerate(ordenes, start=1):
	                if busqueda in quitar_tildes(orden["cliente"]):
	                    total = orden["costo_repuestos"] + orden["costo_mano_obra"]
	                    print(f"{i}. {orden['estado']} | cliente:{orden['cliente']} |tipo: {orden['tipo']} | equipo: {orden['equipo']} | diagnostico: {orden['diagnostico']} |costo_repuesto: ${orden['costo_repuestos']:.2f} |costo_mano_obra: ${orden['costo_mano_obra']:.2f}")
	                    print(f"Total: ${total:.2f}")
	                    encontrado = True
	            if not encontrado:
	                print("No se encontraron ordenes con ese nombre")
	    elif opcion == "6":
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajo registradas")
	        else:
	            pendientes = 0
	            en_proceso = 0
	            entregado = 0
	            desconocido = 0
	            #======================>
	            cobrado = 0.0
	            cobro_pendiente = 0.0
	            monto_desconocido = 0.0
	            total_general = 0.0
	            for orden in ordenes:
	                sub_total = (orden["costo_repuestos"] + orden["costo_mano_obra"])
	                total_general += sub_total
	                if orden["estado"] == "pendiente":
	                    pendientes += 1
	                    cobro_pendiente += sub_total
	                elif orden["estado"] == "en proceso":
	                    en_proceso += 1
	                    cobro_pendiente += sub_total
	                elif orden["estado"] == "entregado":
	                    entregado += 1
	                    cobrado += sub_total
	                else:
	                    desconocido += 1
	                    monto_desconocido += sub_total
	            print(f"Ordenes pendientes: {pendientes}")
	            print(f"Ordenes en proceso: {en_proceso}")
	            print(f"Ordenes entregado: {entregado}")
	            print("========================>")
	            print(f"Dinero cobrado: ${cobrado:.2f}")
	            print(f"Dinero cobro pendiente: ${cobro_pendiente:.2f}")
	            print(f"Dinero total general: ${total_general:.2f}")
	                
	    elif opcion == "7":      
	        if len(ordenes) == 0:
	            print("No hay ordenes de trabajo registradas")
	        else:
	            for i, orden in enumerate(ordenes, start=1):
	                print(f"{i}. Cliente: {orden['cliente']} | Equipo: {orden['equipo']} | Estado: {orden['estado']}")
	            try:
	                num = int(input("Elija el numero a eliminar:\n"))
	                if 1 <= num <= len(ordenes):
	                    orden = ordenes[num - 1]
	                    if orden["estado"] == "entregado":
	                        print("No se puede eliminar una orden ya entregada")
	                    else:
	                        confirmacion = input("Seguro que deseas eliminar esta orden? (s/n):\n").strip().lower()
	                        if confirmacion == "s":
	                            ordenes.pop(num - 1)
	                            guardar_ordenes(ordenes)
	                            print("Su orden ha sido eliminada exitosamente")
	                        else:
	                            print("Eliminacion cancelada")
	                else:
	                    print("Numero fuera de rango")
	            except ValueError:
	                print("Error: Debes ingresar un número válido")
	    elif opcion == "8":
	        print("Saliendo del sistema. ¡Hasta luego!")
	        break
	    else:
	        print("Opción inválida. Elige entre 1 y 8.")
	        
if __name__ == "__main__":
	try:
		main()
	except (KeyboardInterrupt, EOFError):
		print("\n Programa interrumpido por el usuario. ¡Hasta luego!")	    
	                              
	
	
	
	
	
	
	
	
	
	
	    
