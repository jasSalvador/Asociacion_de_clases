from persona import Persona
from tamagotchi import Tamagotchi
from subclases import Lovelichi
from subclases import Mametchi

#Crea una instancia de Persona y asígnale una instancia de Tamagotchi al atributo tamagotchi
tamago = Tamagotchi("Candy", "Turquesa")
persona = Persona("Pebbles", "Picapiedra", tamago)

#Haz que la persona le de comer, cure y juegue con su tamagotchi
persona.jugar_con_tamagotchi()


#instancias sub clases
loveli = Lovelichi("Loveli", "Rosado")
mamet = Mametchi("Polo", "Azul")

loveli.curar()
loveli.reproducir_sonido()
mamet.comer()
mamet.accion()