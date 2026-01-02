import requests
import time

def ver_precio():
    # Esta es la URL pública de Binance
    url = "https://api.binance.com/api/v3/ticker/price?symbol=BTCUSDT"
    
    try:
        respuesta = requests.get(url)
        datos = respuesta.json()
        precio = float(datos['price'])
        print(f"💰 El precio de Bitcoin es: USD {precio:,.2f}")
    except:
        print("Error al conectar...")

print("--- INICIANDO RASTREADOR DE CRYPTO ---")
# Hacemos un bucle que consulte 3 veces
for i in range(3):
    ver_precio()
    time.sleep(2) # Espera 2 segundos entre consulta

print("--- FIN DEL RASTREO ---")
print("\U0001F4B0 very nice") 
# Esto imprime: 💰