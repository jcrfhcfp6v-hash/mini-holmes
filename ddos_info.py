print("================================")
print(" DDOS INTELLIGENCE V1.0")
print("================================")
print("[1] ANALYZE TRAFFIC LOG")
print("[2] DDOS INFORMATION")
print("[3] EXIT")
op=input("Selecciona una opcion: ")
if op=="1":
 path=input("Archivo de logs: ")
 try:
  from collections import Counter
  with open(path) as f: data=Counter(line.split()[0] for line in f if line.split())
  print("REGISTROS:",sum(data.values()))
  for ip,n in data.most_common(10): print(ip,n)
  print("Nota: esto no confirma un ataque DDoS.")
 except Exception as e: print("Error:",e)
elif op=="2": print("DDoS: trafico distribuido que puede afectar la disponibilidad de un servicio.")
input("ENTER para volver...")
