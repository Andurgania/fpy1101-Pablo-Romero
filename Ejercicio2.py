libros_maximo = 120
stock_disponible = 120
historial_prestamos = 0
print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")
while True:
    print("=== MENÚ PRINCIPAL ===")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")
    try:
        opcion = int(input("Seleccione una opción (1-5): "))
    except ValueError:
        print("Opción inválida. Por favor ingresa un número entero del 1 al 5.")
        continue
    if opcion == 1:
        print("Libros disponibles actualmente: ",stock_disponible," de ",libros_maximo,".")
    elif opcion == 2:
        if stock_disponible == 0:
            print("No hay libros disponibles para préstamo en este momento.")
        else:
            while True:
                try:
                    cantidad_prestar = int(input(f"¿Cuántos libros desea solicitar? (Máximo: {stock_disponible} disponibles): "))
                    if cantidad_prestar <= 0:
                        print("La cantidad a solicitar debe ser mayor a 0.")
                    elif cantidad_prestar > stock_disponible:
                        print("No hay suficientes libros. Máximo disponible: ",stock_disponible,".")
                    else:
                        stock_disponible -= cantidad_prestar
                        historial_prestamos += cantidad_prestar
                        print("Préstamo exitoso. Se prestaron ",cantidad_prestar," libro(s).")
                        break
                except ValueError:
                    print("¡Error de datos! Ingresa un número entero válido para la cantidad.")
    elif opcion == 3:
        if stock_disponible == libros_maximo:
            print("Todos los libros están en la biblioteca. No hay inventario por devolver.")
        else:
            while True:
                try:
                    cantidad_devolver = int(input("¿Cuántos libros desea devolver?: "))
                    if cantidad_devolver <= 0:
                        print("La cantidad a devolver debe ser mayor a 0.")
                    elif stock_disponible + cantidad_devolver > libros_maximo:
                        print("Excede el límite de la biblioteca. Solo puedes devolver hasta ", libros_maximo - stock_disponible, " libro(s).")
                    else:
                        stock_disponible += cantidad_devolver
                        historial_prestamos -= cantidad_devolver
                        print("Devolución exitosa. Se recibieron ",cantidad_devolver, " libro(s).")
                        break
                except ValueError:
                    print("¡Error de datos! Ingresa un número entero válido para la devolución.")
    elif opcion == 4:
        print("Total de préstamos activos durante la sesión: ",historial_prestamos,".")
    elif opcion == 5:
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break
    else:
        print("Opción inválida. Por favor ingresa un número entero del 1 al 5.")