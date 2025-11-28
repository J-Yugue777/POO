# #programacion orientada a objetos ejercicio 1 _27-10-2025

# class Persona:
#     def __init__(self, nombre, edad):
#         self.nombre = nombre
#         self.edad = edad

#     def saludar(self):
#         print(f"Hola, mi nombre es {self.nombre} y tengo {self.edad} años.")
# persona1 = Persona(input("Ingrese su nombre: "), int(input("Ingrese su edad: ")))

# persona1.saludar()

# ejercicio 2 poder hacer un circulo y sacar le radio y la circunferencia
# class circulo:
#     def __init__(self,circumferencia,radio):
#         self.circumferencia=circumferencia
#         self.radio=radio
#     def calcular (self):
#         area= 3.14 * (self.radio**2)
#         circumferencia= 2 * 3.14 * self.radio
#         print(f"el area del circulo es: {area} y la circunferencia es: {circumferencia}")

# area_final=circulo(1,int(input("ingrese el radio: ")))

# area_final.calcular()


# class Estudiante:
#     def __init__(self,nombre , edad , grado ):
#         self.nombre=nombre
#         self.edad=edad
#         self.grado=grado
#     def accion(self):
#         print(f"este es {self.nombre}")
#         print(f"a sus {self.edad} esta en grado {self.grado}")

# nombre=input("ingrese su nombre : ")
# edad=int(input("ingrese su edad : "))
# grado=int(input("ingrese l grado cursado : "))


# estudiante=Estudiante(nombre,edad,grado)
# estudiante.accion()

#PROGRAMACION ORIENTADA A OBJETOS EN JUEGO DE LUCHA

import random

class Luchador:
    def __init__(self, nombre, vida, ataque, defensa):
        self.nombre = nombre
        self.vida = vida
        self.vida_maxima = vida
        self.ataque = ataque
        self.defensa = defensa
        self.esta_vivo = True
    
    def atacar(self, objetivo):
        daño_base = self.ataque
        daño_real = max(0, daño_base - objetivo.defender())
        objetivo.recibir_daño(daño_real)
        print(f"{self.nombre} ataca a {objetivo.nombre} causando {daño_real} de daño")
        return daño_real
    
    def recibir_daño(self, daño):
        self.vida -= daño
        if self.vida <= 0:
            self.vida = 0
            self.esta_vivo = False
            print(f"{self.nombre} ha recibido daño")
    
    def defender(self):
        
        defensa_efectiva = self.defensa + random.randint(0, 3)
        return defensa_efectiva
    
    def habilidad_especial(self, objetivo):
        daño = self.ataque * 1.5
        objetivo.recibir_daño(daño)
        print(f"{self.nombre} usa habilidad especial básica: {daño} de daño")
    
    def mostrar_estado(self):
        barra_vida = "█" * int((self.vida / self.vida_maxima) * 20)
        print(f"\n{self.nombre}: [{barra_vida:<20}] {self.vida}/{self.vida_maxima} HP")


class LuchadorRapido(Luchador):
    
    def __init__(self, nombre, vida, ataque, defensa, velocidad):
        super().__init__(nombre, vida, ataque, defensa)
        self.velocidad = velocidad
    
    def habilidad_especial(self, objetivo):
        print(f"{self.nombre} uso ataque especial")
        daño1 = self.ataque * 0.7
        daño2 = self.ataque * 0.7
        
        objetivo.recibir_daño(daño1)
        print(f"Primer golpe: {daño1:.1f} de daño")
        
        if objetivo.esta_vivo:
            objetivo.recibir_daño(daño2)
            print(f"Segundo golpe: {daño2:.1f} de daño")
        
        daño_total = daño1 + (daño2 if objetivo.vida > 0 else 0)
        print(f"Daño total: {daño_total:.1f}")


class Luchadorfuerza(Luchador):
    
    def __init__(self, nombre, vida, ataque, defensa, fuerza_bruta):
        super().__init__(nombre, vida, ataque, defensa)
        self.fuerza_bruta = fuerza_bruta
    
    def habilidad_especial(self, objetivo):
        print(f"{self.nombre} usa ataque critico")
        daño = self.ataque + self.fuerza_bruta
        defensa_ignorada = objetivo.defensa * 0.5
        daño_real = daño - defensa_ignorada
        
        objetivo.recibir_daño(daño_real)
        print(f"Daño extra: {daño_real:.1f}")


class Juego:
    
    def __init__(self, jugador1, jugador2):
        self.jugador1 = jugador1
        self.jugador2 = jugador2
        self.turno = 1
    
    def iniciar_batalla(self):
        print("\n" + "="*50)
        print("inicio comabate")
        print("="*50)
        print(f"\n{self.jugador1.nombre} VS {self.jugador2.nombre}\n")
        
        while self.jugador1.esta_vivo and self.jugador2.esta_vivo:
            print(f"\n{'─'*50}")
            print(f"turno {self.turno}")
            print(f"{'─'*50}")
            
            self.jugador1.mostrar_estado()
            self.jugador2.mostrar_estado()
            print()
            
            if self.jugador1.esta_vivo:
                self.turno_jugador(self.jugador1, self.jugador2)
            
            if not self.jugador2.esta_vivo:
                break
            if self.jugador2.esta_vivo:
                self.turno_jugador(self.jugador2, self.jugador1)
            
            self.turno += 1
        
        self.mostrar_resultado()
    
    def turno_jugador(self, atacante, defensor):
        accion = random.choice(['ataque', 'ataque', 'especial'])
        
        if accion == 'especial':
            atacante.habilidad_especial(defensor)
        else:
            atacante.atacar(defensor)
    
    def mostrar_resultado(self):
        print("\n" , "="*50)
        print("Fin combate")
        print("="*50)
        
        if self.jugador1.esta_vivo:
            print(f"{self.jugador1.nombre} es el vencedor")
            print(f"Vida restante: {self.jugador1.vida}/{self.jugador1.vida_maxima}")
        else:
            print(f"{self.jugador2.nombre} es el vencedor")
            print(f"Vida restante: {self.jugador2.vida}/{self.jugador2.vida_maxima}")
        
        print("\n" , "="*50)


if __name__ == "__main__":
    print("\njuego de pelea \n")
    ryu = LuchadorRapido("jotaro", 100, 15, 8, 18)
    ken = Luchadorfuerza("kenshiro", 120, 18, 12, 22)
    

    
    dummy1 = Luchador("Dummy1", 50, 0, 0)
    dummy2 = Luchador("Dummy2", 50, 0, 0)
    
    ryu.habilidad_especial(dummy1)
    print()
    ken.habilidad_especial(dummy2)
    
    print("\n" + "="*50)
    input("\nPresiona ENTER para comenzar la batalla real...\n")
    
    # Crear y iniciar el juego
    batalla = Juego(ryu, ken)
    batalla.iniciar_batalla()
    