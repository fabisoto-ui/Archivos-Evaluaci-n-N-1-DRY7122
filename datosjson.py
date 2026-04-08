import simplejson as json
import time

# 1. Abrir el archivo
with open('myfile.json', 'r') as access_json:
    nueva_variable = json.load(access_json)

# 2. Extraer datos
token = nueva_variable['access_token']
expira = nueva_variable['expires_in']

# 3. Imprimir (Forma segura)
print("ourjson:", nueva_variable)
print("-" * 30)
print("Token:", token)
print("El token expira en:", expira, "segundos")

