def registro():
    while True:
        nombre_completo = input('Ingrese el nombre completo del socio (para terminar el registro ingrese vacio): ').strip()

        if nombre_completo == '':
            print('fin del registro.')
            break

        partes_nombre = nombre_completo.split()

        if len(partes_nombre) in (2, 3):
            nombre1 = partes_nombre[0]
            nombre2 = partes_nombre[1]
            apellido = partes_nombre[-1]

            while True:
                dni = input('Ingrese el DNI del socio (debe tener 7 u 8 digitos): ').strip()

                if (dni.isdigit() and len(dni) in (7, 8)):
                    break
                else:
                    print('DNI invalido. El DNI debe tener 7 u 8 digitos.')
            
            identificador = f'{nombre1}{len(apellido)}{dni[:3]}'

            print(f'Identificador: {identificador}')
        else:
            print('Nombre invalido. El nombre debe tener al menos un nombre y un solo apellido.')

registro()