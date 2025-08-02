from tamagotchi import Tamagotchi

#Crea la clase Persona con los atributos mencionados
class Persona: 

    def __init__(self, nombre, apellido, tamagotchi):

        self.nombre = nombre
        self.apellido = apellido
        self.tamagotchi = tamagotchi
        

    #metodos
    #Desarrolla los métodos de jugar_con_tamagotchi(), darle_comida() y curarlo() para la clase Persona

    #jugar_con_tamagotchi(): juega e invoca el método de tamagotchi jugar()
    def jugar_con_tamagotchi(self):
        self.tamagotchi.jugar()


    def darle_comida(self):
        self.tamagotchi.comer()


    def curarlo(self):
        self.tamagotchi.curar()

