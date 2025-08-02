# Tamagotchi interactivo en Python 🐾

Proyecto que simula interacción entre una Persona y su Tamagotchi. Está desarrollado en python con una estructura modularizada con clases separadas en archivos diferentes y se emplea herencia para crear subclases.

## Clase Persona 🧍‍♀️
Defina a una persona capaz de interactuar con su Tamagotchi. 

### Atributos: 
* nombre
* apellido
* tamagotchi: instancia de mascota virtual

### Métodos:
* jugar_con_tamagotchi()
* darle_comida()
* curarlo


## Clase Tamagotchi 🐣
Simula comportamiento básico de la mascota virtual 

### Atributos: 
* nombre
* color
* salud
* felicidad
* energía

### Métodos
* jugar()
* comer()
* curar()


## Subclases Tamagotchi ✨
Se incluyen 2 subclases que extienden la clase Tamagotchi y agregan personalidad a cada personaje

### Lovelichi 🎤
* tipo: Pop Star
* sonido: "La la la"

### Método
* reproducir_sonido()

### Mametchi 🧠
* tipo: Inteligente
* característica: Curioso

### Método
* accion()


## Ejecución 📌
En main.py se instancian las clases y se ejecutan los métodos 