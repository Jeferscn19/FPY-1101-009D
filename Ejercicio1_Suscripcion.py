print("===CALCULO DE SUSCRIPCION===")

#Entradas

horas=int(input("Ingrese hora de uso mensual: "))
tipo=int(input("Ingrese tipo de usuario(1-5): "))

#Valores Base
suscripcion=80000
inscripcion=10000

#---------------------
#DESCUENTO SUSCRIPCION
#---------------------

descuento_suscripcion=0

if horas>= 100:
    if tipo==1 or tipo==2:
        descuento_suscripcion=0.25
    elif tipo==3 or tipo==4:
        descuento_suscripcion=0.15
elif 50 <= horas < 100:
    if tipo==1 or tipo==2:
        descuento_suscripcion=0.10
    elif tipo==3 or tipo==4:
        descuento_suscripcion=0.05
else:
    descuento_suscripcion=0
    
#Aplicar el descuento total de suscripcion
valor_suscripcion=suscripcion-(suscripcion*descuento_suscripcion)

#---------------------
#DESCUENTO INSCRPCION
#---------------------
descuento_inscripcion=0

if tipo==1 or tipo==2 or tipo==3:
    descuento_inscripcion=0.10
    
    if horas>= 80:
        descuento_inscripcion=descuento_inscripcion+0.05

#Aplicar descuento inscripcion

valor_inscripcion=inscripcion-(inscripcion*descuento_inscripcion)

#Salidas
print("valor suscripcion: ", valor_suscripcion)
print("valor inscripcion: ", valor_inscripcion)        
