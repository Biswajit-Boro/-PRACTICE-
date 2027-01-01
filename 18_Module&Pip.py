import math
import requests
num = 144
sin1 = 90
print(math.sqrt(num))
print(math.sin(math.radians(sin1)))



a = requests.get("https://api.google.com")
print(a.json())