print ("====================")
print ("    mi calculadora  ")
print ("====================")

while true:
    print("")
    print("¿que operacion deseas realizar?")
    print("1) sumar")
    print("2)restar")
    print("3)dividir")
    print("4)multiplicar")
    print("---------------")

    opcion=input("elige una opcion")
    if opcion=="1":
        num1=input("ingresa el primer numero :")
        num1=int(num1)
        num2=input("ingresa el segundo numero")
        num2=int(num2)
        print("el resultado de la suma es:",num1+num2)

