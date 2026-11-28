# Seminario 1: Introducción a GitHub

**Autora:** Carla Unanue Valero
**Asignatura:** Complementos de telemática

## ¿Qué hace el script?
Este programa en Python actúa como una calculadora y analizador de direcciones IPv4 y subredes. A partir de una dirección IP y una mácara de subred introducidas por el usuario, el script valida que los datos son correctos y calcula:
* La dirección de red.
* La dirección de broadcast.
* La máscara de subred en formato decimal.
* El número total de hosts disponibles en la subred.
* Si se trata de una dirección IP pública o privada.
* La clase a la que pertenece la dirección (A, B, C, D o E).

## ¿Cómo se ejecuta?
Teniendo instalado **Python 3** y descargado el archivo 'prueba.py' se abre una terminal en la carpeta donde se encuentre el archivo y se ejecuta. Es entonces cuando se introduce una dirección IPv4 (por ejemplo, '192.168.1.10') y una máscara de subred (por ejemplo, '255.255.255.0' o '24') cuando el programa lo solicite.

## Desarrollo con GitHub Copilot
* **Prompt utilizado**
  *"Crea un script en Python que pida al usuario una dirección IPv4 y una máscara de subred (por ejemplo, 192.168.1.10 y 255.255.255.0). El programa debe validar que tengan el formato correcto, calcular la dirección de red, la dirección de broadcast y el número total de hosts disponibles."

* **Consultas y modificaciones propias**
  Tras generar el código base y consultar el funcionamiento del parámetro 'strict=False' en 'ipaddress.IPv4Network', se realizaron las siguientes modificaciones:
  1. **Detección de IP pública o privada:** se añadió una comprobación utilizando le propiedad '.is_private' del objeto 'IPv4Address' para indicar al usuario si la dirección pertenece a una red local o pública.
  2. **Clasificación de la dirección IP:** se implementó una estructura condicional extrayendo el primer octeto de la dirección IP para determinar si pertenece a la Clase A, B, C, D o E.
  3. **Salida detallada:** se incluyeron las impresiones por pantalla de la máscara decimal y de los nuevos datos calculados.
