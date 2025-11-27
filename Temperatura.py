print ("¡Bienvenido al progrma  de consulta de temperatura corpora!")


nombre = input("por favor escribe tu nombre: ")
temperatura = float(input("¿cual es tu temperatura coporal actualen °C?"))

if temperatura < 35.0:
    
    print(f"{nombre}, tu temperatura es{temperatura} °C podrias tener hipotermia,")
    
elif temperatura >= 35.0 and temperatura <=37.5:
    print (f"{nombre}, tu temperatura es {temperatura} °C  estas en rango normal. ")
    
else: print(f"{nombre},)tu temperatura es {temperatura} °C tienes fiebre, cuidate.")

print("gacias por usar el programa. !que tengas un exelente dia¡")
    

