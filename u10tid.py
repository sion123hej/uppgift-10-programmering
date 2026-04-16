import os
from datetime import date as Date
from datetime import datetime
import time



print("Välkommen här är dagens datum och tid")


nu = datetime.today()
print(nu)
print("Här är bara datumet!",(nu.date()))

print("Här är tiden just nu!",(nu.time().strftime("%H:%M:%S")))

datum = datetime(2026,3,26)
print( datum.strftime("%d %B %Y "))
print( datum.strftime("%d %b %Y "))

print("Tidtagarur")
input("Tryck på ENTER för att starta tidtagaruret!")
start_time = time.time()
print("Tiden har börjat")
input("Tryck på ENTER när du vill attt den ska sluta!")
stopp_time = time.time()
result = stopp_time - start_time
print(f"STOPPAR! Det gick {result:.2f} sekunder.")


