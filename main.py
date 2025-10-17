def menu():
    import csv
    iport pandas as pd
    while True:
        try:
            print("\nmenu de opciones")
            print("1. Registrar ventas")
            print("2. Guardar cambios CSV")
            print("3. Consultar ventas")
            print("4. Salir")
            opcion = input("Seleccione una opción (1-4): ")
            if opcion == "1":
                registrar_ventas()
                print("Registrar ventas")
            elif opcion == "2":
                print("Guardar cambios CSV")
            elif opcion == "3":
                for venta in registrar_ventas():
                    print('producto:', venta['producto'], 
                    'cantidad:', venta['cantidad'], 
            'precio:', venta['precio'], 
                    'fecha:', venta['fecha'], 
                    'cliente:', venta['cliente'])
                print("Consultar ventas")
            elif opcion == "4":
                print("Saliendo del programa...")
                break
            else:
                print("Opción inválida. Por favor, seleccione una opción válida.")
        except Exception as e:
            print(f"Ocurrió un error: {e}")
            
def registrar_ventas():
    ventas = []
    while True:
        try:
            # Aquí iría la lógica para registrar ventas
            producto = input("Ingrese el nombre del producto: ")
            cantidad = int(input("Ingrese la cantidad vendida: "))
            precio = float(input("Ingrese el precio por unidad: "))
            fecha = input("Ingrese la fecha de la venta (AAAA-MM-DD): ")
            cliente = input("Ingrese el nombre del cliente: ")
            if precio < 0 or cantidad < 0:
                print("El precio y la cantidad deben ser números positivos, por favor intente de nuevo.")
                continue
            ventas.append({
                "producto": producto,
                "cantidad": cantidad,
                "precio": precio,
                "fecha": fecha,
                "cliente": cliente,
            })
            print("Venta registrada correctamente.")
            otra = input("¿Desea registrar otra venta? (s/n): ").strip().lower()
            if otra != 's':
                break
        except ValueError:
            print("Entrada inválida: asegúrese de ingresar números para cantidad y precio.")
            continue
        except Exception as e:
            print(f"Ocurrió un error al registrar la venta: {e}")
            def consultar_ventas()
            try:
                df = pd.read_csv("ventas.csv")
                if df.empty:
                    print("No hay ventas registradas.")
                else:
                    print ('/n Ventas registradas:')
                    df['subtotal'] = df['cantidad'] * df['precio']
                    total = df['subtotal'].sum()
                    print(f'Total de ventas: {total.2f}')
                    producto_mas_vendido = df.groupby('producto')['cantidad'].sum().idxmax()
                    print(f'Producto más vendido: {producto_mas_vendido}')
                    tendencia clientes = df['cliente'].value_counts().idxmax()
                    print(f'Cliente con más compras: {tendencia_clientes}')
            except FileNotFoundError:
                print("No se encontró el archivo de ventas. Por favor, registre ventas primero.")
            except Exception as e:
                print(f"Ocurrió un error al consultar las ventas: {e}")
            continue
        def guardar_ventas(ventas: list):
        try:
            if not ventas:
                print("No hay ventas para guardar.")
                return 
            else:
                with open("ventas.csv", mode="w",newline='') as archivo:
                    guardado = csv.writer(archivo)
                    guardado.writerow(["producto", "cantidad", "precio", "fecha", "cliente"])
                    guardado.writerows()
                    guardado,writerows(ventas)
                print("Ventas guardadas correctamente en ventas.csv")
    return ventas
    
if __name__ == "__main__":
    print("Bienvenido al sistema de gestión de ventas")
    menu()
