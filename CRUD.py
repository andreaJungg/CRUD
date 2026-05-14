#1 - CREATE
#1.1 Y 1.2 DEFINIR ARREGLOS DE INFORMACIÓN
#store = ["Adidas"]
#size = ["M"]
#price = [250.00]
#color = ["Blanco"]
#style = ["Oversize"]
#Unificación en estructura de datos
products = [ #products estructura general
    {"store": "Adidas",
     "size" : "M",
     "price" : 250.00,
     "color" : "Blanco",
     "style" : "Oversize",
     "active" : True
     }
]
#1.3 - ESTABLECIMIENTO DEL LIMITE DE REGISTROS
limit_regs = int(input("Cuantas prendas desea agregar? "))
for cicle in range(limit_regs):
    print(f"\n---Ingreso de prenda #{cicle + 1}---")
    #INGRESO DE DATOS
    new_store= input("Ingrese una nueva prenda: ")
    new_size = input("Ingrese tamaño de la prenda: ")
    new_price = float(input("Ingrese precio de la prenda: "))
    new_color = input("Ingrese color de la prenda: ")
    new_style = input("Ingrese estilo de la prenda: ")
    #1.4 VALIDACIÓN DE DATOS (INGRESOS)
    if (new_price < 125 or new_price > 350):
        print("Precio de articulo no aplica...")
    else:
        #1.5 Y 1.6 INGRESO DE APENDICES
        #name.append(new_gameName)
        #genre.append(new_genre)
        #price.append(new_price)
        #yearOld.append(new_YO)
        #console.append(new_console)
       products.append({
            "store" : new_store,
            "size" : new_size,
            "price" : new_price,
            "color" : new_color,
            "style" : new_style,
            "active" : True
        })
       print("Datos guardados exitosamente...")

#2 - READ - MUESTREO DE DATOS

print("\nLISTA DE JUEGOS: \n")
#print(name)
#print(genre)
#print(price)
#print(yearOld)
#print(console)
#Muestreo de datos usando estructura
#Automatización de muestreo de datos con ciclo for (genera estructura en la impresion)
for reg_position in products:
    position = products.index(reg_position)
    print("\nPosicion de registro: ", position )
    print("\nNombre de la prenda: ", reg_position["store"])
    print("\ntamaño de la prenda: ", reg_position["size"])
    print("\nPrecio de la prenda: ", reg_position["price"])
    print("\nColor de la prenda: ", reg_position["color"])
    print("\nEstilo de la prenda: ", reg_position["style"])
    print("\n")
#muestreo del arreglo sin estructura y sin saltos línea
print(products)

#3 - SEARCH - BUSQUEDAS
print("Busqueda de registros: ")
#search = input("Ingrese la marca de la prenda: ")
#position = products.index(search)
#print(position)
search_name = input("Ingrese el nombre de marca de prenda: ")
flag = False #bandera de busqueda se inicia en falso y se cambia a verdadero si el registro esta encontrado
for lenght_products in range(len(products)):
    if products[lenght_products]["store"] == search_name:
        print("Nombre encontrado - mostrando resultados...")
        flag = True
        print(products[lenght_products])
if flag == False:
    print("Nombre no encontrado")

#4 - UPDATE - ACTUALIZACIÓN DE REGISTROS COMPLETOS
print("\nActualización de datos\n")
update_name = input("Ingrese el nombre de marca de prenda a actualizar: ")
flag_update = False
for position in range(len(products)):
    if products[position]["store"] == update_name:
        flag_update = True
        print("Registro encontrado...")
        print(products[position])
        #Reemplazo de datos
        replace_store = input("Ingrese el nombre de marca de prenda a reemplazar: ")
        replace_size = input("Ingrese el tamaño de la prenda a reemplazar: ")
        replace_price = float(input("Ingrese precio de la prenda a reemplazar: "))
        replace_color = input("Ingrese el color de la prenda a reemplazar: ")
        replace_style = input("Ingrese estilo de la prenda a reemplazar: ")
        #Actualización de posiciones en el arreglo
        products[position]["store"] = replace_store
        products[position]["size"] = replace_size
        products[position]["price"] = replace_price
        products[position]["color"] = replace_color
        products[position]["style"] = replace_style
        print("Registro actualizado correctamente")
    #Caso de error, o caso de no existir el registro
if flag_update == False:
   print("Registro no encontrado")

#5 DELETE LÓGICA - ELIMINAR REGISTROS
print("\nEliminacion de registros logicamente\n")
delete_store = input("Ingrese el nombre de la marca de prenda a eliminar: ")
delete_flag = False
for position in range(len(products)):
    if products[position]["store"] == delete_store:
        delete_flag = True
        print("Registro encontrado...")
        #Eliminación lógica
        products[position]["active"] = False
        print("Registro eliminado correctamente...")
#ERROR - EN CASO DE QUE LA FLAG NO SE MARQUE ACTIVA
if delete_flag == False:
    print("Registro no se encuentra")

#MOSTRAR DATOS FINALES
#MARCAR POSICIONES LOGICAS DE REGISTROS
print("\nLista final de datos\n")
for reg_position in products:
    print("\nPosicion de registro: ", reg_position)







