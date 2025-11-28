import sqlite3

def insertar():
    db_1=sqlite3.connect('novels.db')
    print("funcion insertar activa...")
    nombre=input("ingrese el nombre de la novela: ")
    autor=input("ingrese el autor de la novela: ")
    genero=input("ingrese el genero de la novela: ")
    paginas=int(input("ingrese la cantidad de paginas de la novela: "))

    consulta=db_1.cursor()
    consulta="INSERT INTO tabla (nombre, autor, genero, paginas) VALUES" \
    "('{}', '{}', '{}', {})".format(nombre, autor, genero, paginas)
    print(consulta)
    db_1.execute(consulta)
    db_1.commit()
    db_1.close()




#consulta 

def consultar():
    db2=sqlite3.connect('novels.db')
    print("funcion consultar activa...")

    db2.row_factory=sqlite3.Row
    consulta=db2.cursor()
    consulta.execute("SELECT * FROM tabla")
    filas=consulta.fetchall()
    lista=[]
    for fila in filas:
        lista.append(fila['nombre'])
        lista.append(fila['autor'])
        lista.append(fila['genero'])
        lista.append(fila['paginas'])
        print("Nombre: ", fila['nombre'])
        print("Autor: ", fila['autor'])
        print("Genero: ", fila['genero'])
        print("Paginas: ", fila['paginas'])
        print("---------------")
    db2.close()


#menu

def menu():

    opcion=int(input("ingrese 1 para insertar una novela ," \
    " ingrese 2 para consultar las novelas: "))
    if opcion==1:
        insertar()
        menu()
    elif opcion==2:
        consultar()
        menu()
    else:
        print("opcion no valida")

menu()

var=input("presione enter para salir...")
c=var**3
print(c)