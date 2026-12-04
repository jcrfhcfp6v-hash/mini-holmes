import socket
import requests
exec(open("banner.py").read())
while True:
 print("\n=== MINI HOLMES OSINT V2 ===")
 print("1. Consultar DNS")
 print("2. Informacion RDAP")
 print("3. IP LOOKUP")
 print("4. DOMAIN INTELLIGENCE")
 print("5. Salir")
 op=input("Selecciona: ")
 if op=="1":
  d=input("Dominio: ")
  try: print("IP:",socket.gethostbyname(d))
  except Exception as e: print("Error:",e)
 elif op=="2":
  d=input("Dominio: ")
  try:
   r=requests.get("https://rdap.org/domain/"+d,timeout=15)
   print("Estado:",r.status_code)
   if r.status_code==200: print("Dominio:",r.json().get("ldhName"))
   else: print("Sin informacion")
  except Exception as e: print("Error:",e)
 elif op=="3": exec(open("ip_lookup.py").read())
 elif op=="4": exec(open("domain_info.py").read())
 else: print("Opcion no valida")

