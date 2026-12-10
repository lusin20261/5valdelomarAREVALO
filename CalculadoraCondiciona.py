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
        num1 = input("ingresa el primer numero :")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero")
        num2 = int(num2)
        print("el resultado de la suma es:",num1+num2)
    elif opcion=="2":
        num1 = input("ingresa el primer numero :")
        num1 = int(num1)
        num2 = input("ingresa el segundo numero :")
        num2 = int(num2)
        print("el resultado es resta es :",num1-num2)
    elif opcion=="3":
        num1 = input("ingresa el primer numero :")
        num1 = int(num1)
        num2 = input("inresa el segundo numero :")
        num2 = int(num2)
        print("el resultadode la multiplicacion es :",num1*num2)
    elif opcion=="4":
       num1 = input("ingresa el primer numero :")
       num1 = int(num1)
       num2 = input("ingresa el segundo numero :")
       num2 = int(num2)
       print("el resultadode dividir :",num1/num2)
    elif opcion=="5":
       num1 = input("ingresa el primer numero :")
       nmu1 =   