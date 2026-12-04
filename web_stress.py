exec(open("web_dashboard.py").read())
import requests,time
from datetime import datetime
print("=== WEB STRESS TEST PRO ===")
u=input("URL: ").strip()
if not u.startswith("http"): u="https://"+u
total=ok=errors=0
tiempos=[]
print("MONITOR ACTIVO | Cada 5 segundos")
while True:
 cmd=input("ENTER para comprobar | 0 para salir: ").strip()
 if cmd=="0": break
 total+=1
 try:
  t=time.time()
  r=requests.get(u,timeout=10)
  ms=(time.time()-t)*1000
  tiempos.append(ms)
  if r.status_code==200: ok+=1; estado="ONLINE"
  else: errors+=1; estado="HTTP "+str(r.status_code)
 except Exception:
  errors+=1; ms=0; estado="SIN RESPUESTA"
 prom=round(sum(tiempos)/len(tiempos),2) if tiempos else 0
 disp=round(ok/total*100,2)
 print("\n",datetime.now())
 print("Estado:",estado,"|",round(ms,2),"ms")
 print("Comprobaciones:",total,"| Correctas:",ok,"| Errores:",errors)
 print("Promedio:",prom,"ms | Disponibilidad:",disp,"%")
 print("RENDIMIENTO: ["+"#"*min(int(disp/10),10)+"-"*(10-min(int(disp/10),10))+"]")
 with open("web_report.txt","a") as f: f.write(f"{datetime.now()} | {estado} | {ms:.2f} ms\n")
print("Monitor detenido. Informe: web_report.txt")
