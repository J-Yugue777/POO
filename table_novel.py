import sqlite3

conexion=sqlite3.connect('novels.db')
consulta=conexion.cursor()
tabla="CREATE TABLE tabla (id INTEGER PRIMARY KEY AUTOINCREMENT, nombre TEXT, autor TEXT, genero TEXT, paginas INTEGER )"

print(tabla)


if(consulta.execute(tabla)):
    print("la tabla fue creada con excito")
else:
    print("error al crearla , algo salio mal")

consulta.close()
conexion.commit()
conexion.close()

