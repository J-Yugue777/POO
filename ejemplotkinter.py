from tkinter import *

class interfaz:
    def __init__(self, contenedor):
        self.textoE3=StringVar()
        self.e1=Label(contenedor, text="convertir celsios a fathenheit",fg ="black", bg="gold")
        self.e2=Label(contenedor, text="Celsius",fg ="black")
        self.e3=Label(contenedor, text="fahrenheit",fg ="black")
        self.e4=Button(contenedor, text="convertir",fg ="black", bg="cyan", command=self.convertir)
        self.e5=Entry(contenedor, fg="black", bg="white")
        self.e6=Label(contenedor, text="",fg ="red" , textvariable=self.textoE3)
        self.e1.grid(column=0,row=0, columnspan=2)
        self.e2.grid(column=0, row=1)
        self.e3.grid(column=0, row=2)
        self.e4.grid(column=1, row=3,columnspan=2)
        self.e5.grid(column=1, row=1)
        self.e6.grid(column=1, row=2)
    def convertir(self):
        celsius=float(self.e5.get())
        fahrenheit=(celsius * 9/5) + 32
        self.textoE3.set(fahrenheit)


# class interfaz:
#     def __init__(self, contenedor):
#         self.e1=Label(contenedor, text="HOLA MUNDO",fg ="red", bg="black")
#         self.e1.place(x=20,y=30,width=120,height=25)


ventana=Tk()
my_interfaz=interfaz(ventana)
ventana.mainloop()



