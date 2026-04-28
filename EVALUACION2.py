descuento=0
subtotal=0
print('''
      Producto  Unidad de Medida  Precio 
      -------------------------------------
      1)Lipigas    15 kilos         $15.500
      2)Gasco      11 kilos         $10.000
      3)Gasco      15 kilos         $13.500
      4)Abastible  45 kilos         $45.000
      ''')
op=int(input("Seleccione:"))
if op <=0 or op >4:
    print("Opcion incorrecta")
else:
    cantidad=int(input("Cantidad de cilindros?"))
    if cantidad<=0:
        print("Ingreso cantidad incorrecta")
    else:
        if op ==1:
            subtotal= 15500* cantidad
        elif op ==2:
            subtotal= 10000*cantidad
        elif op==3:
            subtotal= 13000*cantidad
        else:
            subtotal= 45000+cantidad
        print(f"Su subtotal es de {subtotal}")
        if cantidad >=3 and op !=2:
            if op ==1:
                descuento=subtotal * 0.1
            if op== 3:
                descuento=subtotal * 0.05
            else:
                descuento=subtotal * 0.03
            print(f"Tiene descuento el cual es {descuento}")
        print(f"Total a pagar {subtotal-descuento}")