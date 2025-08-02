#Crea la clase Tamagotchi con los atributos mencionados
class Tamagotchi:

    def __init__(self, nombre, color, salud=100, felicidad=100, energia=100): #Puedes colocar valores default para salud, felicidad y energía

        self.nombre = nombre
        self. color = color
        self. salud = salud
        self. felicidad = felicidad
        self. energia = energia


    #Métodos:
    #Desarrolla los métodos de jugar(), comer() y curar() para la clase Tamagotch

    #jugar(): incrementa la felicidad en 10, disminuye la salud en 5
    def jugar(self):
        #print("Jugando")
        self.felicidad += 10
        self.salud -= 5
        print(f"La felicidad del Tamagotchi {self.nombre} aumento a: {self.felicidad} pero su salud disminuyo a: {self.salud}")

    #comer(): incrementa la felicidad en 5, aumenta la salud en 10
    def comer(self):
        self.felicidad += 5
        self.salud += 10
        print(f"Se aumento la felicidad de {self.nombre} a: {self.felicidad} y la salud a: {self.salud}")


    #curar(): incrementa la saludo en 20, disminuye la felicidad en 5
    def curar(self):
        self.salud += 20
        self.felicidad -= 5
        print(f"La salud de {self.nombre} ha aumentado a: {self.salud} pero su felicidad ha bajado a: {self.felicidad}")