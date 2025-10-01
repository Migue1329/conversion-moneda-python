   # Paso 1: Definir el valor actual del euro y dolar con respecto al peso mexicano

tipo_cambio_eur_a_mxn = 23.70 # En caso más realista habría que consumir información actualizada de una BBD o API
tipo_cambio_usd_a_mxn = 20.75 # En caso más realista habría que consumir información actualizada de una BBD o API


   # Paso 2: Solicitar al usuario el tipo de conversión( euro a mexicano o dolar a Mex)

tipo_conversion = input("Ingrese la moneda origen para la conversión(EUR/USD): ")


   # Paso 3 : Solictar al usuario el monto a convertir

monto_a_convertir = float(input("Ingrese el monto a convertir: "))

   # Pso 4: Realizar la conversión utilizando el tipo de cambio correspondiente

   # Mostrar el resultado de la conversión al usuario 
if tipo_conversion.upper() == "EUR":
    resultado = monto_a_convertir * tipo_cambio_eur_a_mxn
    print("El resultado de la conversion de EUR a Mxn es : ", resultado)
elif tipo_conversion.upper() == "USD":
    resultado = monto_a_convertir * tipo_cambio_usd_a_mxn
    print("El resultado de la conversion de USD a MXN es : ",resultado)
else:
    print("No está disponible este tipo de conversión actualmente")
    

