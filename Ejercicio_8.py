correo = input("Ingresa tu correo: ")

def validar_email(correo):
    return "@" in correo

if validar_email(correo):
    print("El correo es válido.")
else:
    print("El correo no es válido.")