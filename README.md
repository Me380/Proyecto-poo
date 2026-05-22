# Programación orientada a objetos en Python

Presentamos la resolucion de los 18 bloques de ejercicios de la Guía Experimental 1. 

Implementamos una arquitctura MVC (Model-View-Controller) en consola, utilizando una clase `Menu` reutilizable, submenús por bloques y validaciones de datos en todos los procesos, con codigos en ingles.

# Instrucciones de Ejecución 
1. Abra una terminal en la carpeta raíz del proyecto.
2. Ejecute el comando: `python main.py`
3. El sistema mostrará un Menú General que permitira al accesos a los Menús por Bloque
4. Siga las instrucciones en pantalla.


Uso de la IA

=============================================================================================================================
BLOQUE 0: Poo

1. IA Utilizada: Gemini 

2. Prompt para entender:

Explícame y dame un ejemplo para entender la diferencia exacta entre una Clase y un Objeto.

3. Prompt para proceso similar: 

Quiero practicar este tema con un ejercicio, pídeme que cree una clase llamada 'Vehiculo' y que instancie dos objetos.  

4. Resolución del proceso similar:

```python
class Vehiculo:
    def __init__(self, marca, modelo):
        self.marca = marca
        self.modelo = modelo

v1 = Vehiculo("Toyota", "Corolla")
v2 = Vehiculo("Ford", "Fiesta")
```

5. Repetición del proceso: 

Entendí que la clase es el una plantilla y el objeto es la instancia en memoria. Así pude definir la clase Persona de la guía.

=========================================================================================================================
BLOQUE 1: El contructor_init_

1. IA Utilizada: Gemini

2. Prompt para entender: 

Explícame cómo usar raise ValueError en el __init__ para validar precios negativos.

3. Prompt para proceso similar: 

Quiero practicar con un ejericico similar, pideme una clase 'Sensor' que valide que el valor no sea menor a 0.

4. Resolución del proceso similar:

```python
class Sensor:
    def __init__(self, valor):
        if valor < 0:
            raise ValueError("Valor inválido")
        self.valor = valor
```

5. Repetición del proceso: 

Aprendí a usar validaciones defensivas en el constructor para la clase Producto

=============================================================================================================================
BLOQUE 2: VARIABLES Y TIPOS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo funciona el slicing [1:4] en una lista de Python?

3. Prompt para proceso similar: 

Dame una lista de 5 IPs y pídeme extraer de la segunda a la cuarta.

4. Resolución del proceso similar:

```python
ips = ["1.1", "2.2", "3.3", "4.4", "5.5"]
print(ips[1:4]) # Obtiene índices 1, 2 y 3
```

5. Repetición del proceso: 

Comprendí que el índice final es exclusivo, no se incluye.

===========================================================================================================================
BLOQUE 3: OPERADORES

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cuál es la diferencia entre == e is?

3. Prompt para proceso similar: 

Crea un ejercicio con dos listas iguales para probar == e is.

4. Resolución del proceso similar:

```python
a, b = [1], [1]
print(a == b) 
print(a is b) 
```

5. Repetición del proceso: 

Entendí que is valida si es el mismo objeto físico en la RAM.

===========================================================================================================================
BLOQUE 4: ENTRADA Y SALIDA

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Por qué input() + input() concatena en lugar de sumar?

3. Prompt para proceso similar: 

Dame un ejericcio para practicar, pideme sumar dos números del usuario correctamente usando casting.

4. Resolución del proceso similar:

```python
n1 = float(input("Num 1: "))
n2 = float(input("Num 2: "))
print(n1 + n2)
```

5. Repetición del proceso: 

Entendí que el casting a float o int es obligatorio para cálculos.

=============================================================================================================================
BLOQUE 5: CONDICIONALES

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo estructurar un if-elif-else para rangos de notas?

3. Prompt para proceso similar: 

Dame un ejercicio para practicar, pideme evaluar una señal Wi-Fi: >80 Excelente, >50 Buena, sino Mala.

4. Resolución del proceso similar:

```python
sig = 60
if sig > 80: 
    print("Excelente")
elif sig > 50: 
    print("Buena")
else: 
    print("Mala")
```

5. Repetición del proceso: 

Con este proceso entendi que hay que aplicar este orden lógico para el sistema de calificaciones A-D.

============================================================================================================================
BLOQUE 6: BUCLES

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo funciona la List Comprehension?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pideme crear una lista de impares del 1 al 10 en una sola línea.

4. Resolución del proceso similar:

```python
impares = [x for x in range(1, 11) if x % 2 != 0]
```

5. Repetición del proceso: 

Comprendí la estructura compacta para aplicarla a los cuadrados de pares.

=============================================================================================================================
BLOQUE 7: FUNCIONES

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Para qué sirve *args en una función?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pídeme una función que sume n números usando *args.

4. Resolución del proceso similar:

```python
def sumar(*args): 
    return sum(args)
```

5. Repetición del proceso: 

Entendí que *args empaqueta los argumentos en una tupla.

============================================================================================================================
BLOQUE 8: LISTAS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Por qué al copiar una lista con = se modifican ambas?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pídeme copiar una lista de routers sin que se vinculen.

4. Resolución del proceso similar:

```python
r1 = ["Cisco"]
r2 = r1.copy()
```

5. Repetición del proceso: 

Aprendí el concepto de referencia vs copia superficial.

===========================================================================================================================
BLOQUE 9: TUPLAS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo desempaquetar una tupla usando el asterisco?

3. Prompt para proceso similar: 

Dame un ejericico pra practicar, pídeme desempaquetar (1,2,3,4) en a, b, *resto.

4. Resolución del proceso similar:

```python
a, b, *resto = (1, 2, 3, 4) # a=1, b=2, resto=[3,4]
```

5. Repetición del proceso: 

Comprendí cómo capturar elementos sobrantes en una lista.

=========================================================================================================================
BLOQUE 10: DICCIONARIOS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Es mejor usar dict['key'] o dict.get('key')?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pídeme buscar una clave inexistente en un dict de servidor.

4. Resolución del proceso similar:

```python
srv = {"ip": "1.1"}
print(srv.get("mac", "N/A")) 
```

5. Repetición del proceso: 

Entendí que .get() evita el error KeyError.

=========================================================================================================================
BLOQUE 11: CONJUNTOS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Qué es la diferencia simétrica ^?

3. Prompt para proceso similar: 

Dame un ejercicio para practicar, pídeme hallar IPs no comunes entre dos redes usando sets.

4. Resolución del proceso similar.

```python
r1, r2 = {1, 2}, {2, 3}
print(r1 ^ r2) 
```

5. Repetición del proceso: Comprendí la operación lógica tras (A|B) - (A&B).

=============================================================================================================================
BLOQUE 12: EXCEPCIONES

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo atrapar ValueError e IndexError por separado?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pídeme un try/except para división y manejo de listas.

4. Resolución del proceso similar:

```python
try: 
    print(1/0)
except ZeroDivisionError: 
    print("Error cero")
```

5. Repetición del proceso: 

Aprendí a jerarquizar errores para dar feedback al usuario.

============================================================================================================================
BLOQUE 13: DECORADORES

1. IA Utilizada: Gemini

2. Prompt para entender:

¿Qué es una función 'wrapper'?

3. Prompt para proceso similar:

Dame un ejercicio para practicar, pídeme un decorador que imprima 'Ping...' antes de conectar.

4. Resolución del proceso similar:

```python
def dec(f):
    def w(): 
        print("Ping...") 
        return f()
    return w
```

5. Repetición del proceso: 

Entendí la inyección de comportamiento sin modificar la función original.

============================================================================================================================
BLOQUE 14: UNPACKING DICCIONARIOS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cómo unir dos diccionarios con ?

3. Prompt para proceso similar: 

Dame un ejercicio para practicar, pídeme combinar configuración de red y hardware con .

4. Resolución del proceso similar:

```python
c1, c2 = {"ip": 1}, {"ram": 8}
total = {**c1, **c2}
```

5. Repetición del proceso: 

Comprendí el desempaquetado de pares clave-valor

==========================================================================================================================
BLOQUE 15: ORDEN SUPERIOR

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Cuál es la diferencia entre map y filter?

3. Prompt para proceso similar: 

Dame un ejericico para practicar, pídeme usar map para sumar 1 y filter para pares.

4. Resolución del proceso similar:

```python
res = list(filter(lambda x: x%2==0, map(lambda x: x+1, [1,2,3])))
```

5. Repetición del proceso: 

Aprendí a encadenar transformaciones usando lambdas.

=============================================================================================================================
BLOQUE 16: ARCHIVOS Y JSON

1. IA Utilizada: Gemini

2. Prompt para entender:

¿Cómo usar json.dump y json.load?

3. Prompt para proceso similar: 

Dame un ejericicio para practicar, pídeme guardar un dict de firewall en un .json y leerlo.

4. Resolución del proceso similar:

```python
import json

with open("f.json", "w") as f: 
    json.dump({"p": 80}, f)
```

5. Repetición del proceso: 

Asimilé el flujo de persistencia de datos en disco.

===========================================================================================================================
BLOQUE 17: MIXINS

1. IA Utilizada: Gemini

2. Prompt para entender: 

¿Por qué un Mixin no debe heredarse solo?

3. Prompt para proceso similar: 

Dame un ejericio para practicar, pídeme crear un Mixin de exportación XML para un dispositivo.

4. Resolución del proceso similar:

```python
class XMLMixin:
    def to_xml(self, d): 
        return f"<v>{d}</v>"
```

5. Repetición del proceso: 

Comprendí la herencia múltiple para dotar de capacidades extra a una clase.
