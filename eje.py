class persona:
    def __init__(self, nombre, edad):
        self.nombre=nombre
        self.edad=edad 
        print(f"hola mi nombre es {self.nombre} y tengo {self.edad} años")
    def cumpleaños(self):
        self.edad +=1
        print(f"feliz cumpleaños {self.nombre} ahora tienes {self.edad} años")
juan=persona("juan", 25)
juan.cumpleaños()
juan.cumpleaños()