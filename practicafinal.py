#Paso 1: Definir el valor actual del Euro y Dolar con respecto al peso mexicano.
tipo_cambio_eur_a_mex=23.79 #En un caso real se debería extraer información de una base de datos o de un APPI.
tipo_cambio_usd_a_mex=20.75
    
#Paso 2: Ingresar cantidad, y tipo de cambio
tipo_cambio=str(input("Seleccione tipo de cambio (EUR/USD): ")).upper()
monto=float(input("Ingrese total: "))

#Paso 2: En base a la cantidad y tipo de cambio realizar conversión
if tipo_cambio=="EUR":
         resultado=tipo_cambio_eur_a_mex*monto
         print("El resultado de la conversión es:$ ",resultado)
elif tipo_cambio=="USD":
        resultado=tipo_cambio_usd_a_mex*monto
        print("El resultado de la conversión es:$ ",resultado)
else:
        print("Lo sentimos, no es posible realizar la conversión")

#Paso 3: Arrojar el resultado de la conversión.