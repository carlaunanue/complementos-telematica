import ipaddress


def main():
    while True:
        direccion = input("Introduce una dirección IPv4: ").strip()
        mascara = input("Introduce una máscara de subred: ").strip()

        try:
            direccion = ipaddress.IPv4Address(direccion)
            red = ipaddress.IPv4Network((direccion, mascara), strict=False)
        except ValueError as error:
            print(f"Entrada no válida: {error}")
            print("Comprueba la dirección IPv4 y que la máscara sea válida y contigua.\n")
        else:
            if red.prefixlen >= 31:
                hosts_disponibles = red.num_addresses
            else:
                hosts_disponibles = red.num_addresses - 2

            # Comprobar si la dirección introducida es privada o pública
            if direccion.is_private:
                tipo_direccion = "privada"
            else:
                tipo_direccion = "pública"

            # Calcular la clase según el primer octeto
            primer_octeto = int(str(direccion).split('.')[0])
            if 1 <= primer_octeto <= 126:
                clase = "A"
            elif 128 <= primer_octeto <= 191:
                clase = "B"
            elif 192 <= primer_octeto <= 223:
                clase = "C"
            elif 224 <= primer_octeto <= 239:
                clase = "D (multicast)"
            elif 240 <= primer_octeto <= 255:
                clase = "E (experimental)"
            else:
                clase = "Desconocida"

            print(f"\nDirección de red: {red.network_address}")
            print(f"Dirección de broadcast: {red.broadcast_address}")
            print(f"Máscara de subred: {red.netmask}")
            print(f"Hosts disponibles: {hosts_disponibles}")
            print(f"Tipo de dirección: {tipo_direccion}")
            print(f"Clase de dirección: {clase}")
            break


if __name__ == "__main__":
    main()