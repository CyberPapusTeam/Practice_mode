print ("Hola m")

class Persona:
    def __init__(self, nombre, edad ):
        self.nombre = nombre
        self.edad = edad

    def Nombre (self):
        print (f"Hola me llamo: {self.nombre}")

    def Edad (self):
        print (f"La persona {self.nombre} tiene {self.edad} de edad")

usuario = Persona("Adrian", 19)
usuario.Nombre()
usuario.Edad()
usuario2 = Persona("Alda", 19)
usuario2.Nombre()
usuario2.Edad()
usuario3 = Persona("Edwin", 21)
usuario3.Nombre()
usuario3.Edad()