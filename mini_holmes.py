import socket
import requests

while True:
 exec(open("dashboard.py").read())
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
 elif op=="5": break
 elif op=="6": exec(open("phone_info.py").read())
 elif op=="7": exec(open("tiktok_info.py").read())
 elif op=="8": exec(open("username_info.py").read())
 elif op=="9": exec(open("social_info.py").read())
 elif op=="10": exec(open("ddos_info.py").read())
 elif op=="11": exec(open("web_stress.py").read())
 elif op=="8": exec(open("username_info.py").read())
 else: print("Opcion no valida")
