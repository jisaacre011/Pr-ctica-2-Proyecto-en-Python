import requests

def obtener_precio_bitcoin():
    print("--- CONSULTA DE MERCADO ---")
    url = "https://api.coindesk.com/v1/bpi/currentprice/DOP.json"
    
    try:
        respuesta = requests.get(url)
        datos = respuesta.json()
        
        precio = datos['bpi']['USD']['rate']
        actualizacion = datos['time']['updated']
        
        print(f"Moneda: Bitcoin (BTC)")
        print(f"Precio actual: ${precio} USD")
        print(f"Última actualización: {actualizacion}")
        print("---------------------------")
        
    except Exception as e:
        print("Error al conectar con la API financiera.")

if __name__ == "__main__":
    obtener_precio_bitcoin()