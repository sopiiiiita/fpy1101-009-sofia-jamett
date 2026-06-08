libros_disponibles=120
total_prestamos=0
total_devuelto=0

print("¡Bienvenido al sistema de gestión de préstamos de la Biblioteca Central!")

while True:
    print("===MENÚ PRINCIPAL===")
    print("1. Libros disponibles")
    print("2. Realizar préstamo")
    print("3. Devolver préstamo")
    print("4. Historial de préstamos")
    print("5. Salir")
    
    while True:
        try:
            opcion=int(input("Ingrese el número de la opción deseada: "))   
            break 
        except:
            print("¡Cantidad inválida! por favor ingrese un numero valido.")

    if opcion == 1:
        print("Los libros disponibles son: ", libros_disponibles)  
    elif opcion == 2:
        while True:
            try:
                libros_prestamo=int(input("Ingrese la cantidad de libros a prestar: "))   
                if libros_disponibles<=0:
                    print("¡Cantidad inválida! por favor ingrese un numero positivo.")    
                else:
                    if libros_prestamo > libros_disponibles:
                        print("La cantidad de libros a prestar, no puede superar el total de libros disponibles.")
                    else:
                        break
            except:
                print("¡Cantidad inválida! por favor ingrese un numero valido.")
        
        libros_disponibles = libros_disponibles - libros_prestamo
        total_prestamos = total_prestamos + libros_prestamo


        if libros_disponibles==0:
            print("Libros sin stock, no se pueden realizar préstamos.")
        else:
            print("Su libro ha sido prestado con éxito. ¡Disfrútalo!")       
            presatamos_activos=+1
   
    elif opcion == 3:
      try:
        libros_devolucion=int(input("Ingrese la cantidad de libros a devolver: "))
        if libros_devolucion<=0:
            print("¡Cantidad inválida! por favor ingrese un numero positivo.")   
        else:
            if libros_devolucion > libros_disponibles:
                print("La cantidad de libros a devolver, no puede superar el total de préstamos activos.")
            else:
                print("¡Gracias por devolver el libro! Esperamos que lo hayas disfrutado.")    
                presatamos_activos=+1
                
      except:
        print("¡Cantidad inválida! por favor ingrese un numero valido.")
      
      libros_disponibles = libros_disponibles + libros_devolucion
      total_devuelto = total_devuelto + libros_devolucion

    elif opcion == 4:
        print("===HISTORIAL DE PRÉSTAMOS===")
        print("Total de libros prestados: ", total_prestamos)
        print("Total de libros devueltos: ", total_devuelto)
    elif opcion == 5:
        print("Gracias por utilizar nuestro software, hasta la próxima.")
        break
    else:
        print("Opcion inválida")    




    
