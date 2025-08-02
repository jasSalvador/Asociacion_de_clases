from tamagotchi import Tamagotchi

class Lovelichi(Tamagotchi):
    def __init__(self, nombre, color):
        super().__init__(nombre, color)
        self.tipo = "Pop Star"
        self.sonido = "La la la!"
    
    #metodo
    def reproducir_sonido(self):
        print(f"{self.nombre} la super {self.tipo} está cantando {self.sonido}")



class Mametchi(Tamagotchi):
    def __init__(self, nombre, color):
        super().__init__(nombre, color)
        self.tipo = "Inteligente"
        self.caracteristica = "Curioso"
    
    #metodo
    def accion(self):
        print(f"{self.nombre} el tamagotchi más {self.tipo} y {self.caracteristica} está aprendiendo a programar")

