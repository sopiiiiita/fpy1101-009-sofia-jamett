especialisats_senior=0
residentes_junior=0

while True:
    try:
        cantidad=int(input("Cuántos médicos desea registrar?:  "))
        if cantidad >0:
            break
        else:
            print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")
    except ValueError:
        print("¡Registro médico inválido! Ingresa un entero positivo para continuar.")   

for i in range(1, cantidad + 1):
    print(f"\n---Médico {i}---:")

    while True:
        nombre = input("Ingrese el nombre del profesional: ")
        if len(nombre) >= 6 and " " not in nombre:
            break
        else:
            print("¡Nombre inválido! El nombre debe tener al menos 6 caracteres y sin espacios")

    while True:
        try:
            experiencia=int(input("Ingrese los años de experiencia clínica: "))    
            if experiencia>0:
                break
            else:
                print("¡Años de experiencia inválidos! Ingresa un número entero positivo para continuar.")    
        except ValueError:
            print("¡Años de experiencia inválidos! Ingresa un número entero positivo para continuar.")

    if experiencia > 5:
        especialisats_senior += 1
        print(f"{nombre} Clasificado como: Especialista senior.")
    else:
        residentes_junior += 1
        print(f"{nombre} Clasificado como: Residente junior.")

print(f"\n¡El hospial cuenta con {especialisats_senior} especialistas senior y {residentes_junior} residentes junior! ¡Sistema listo para operar")