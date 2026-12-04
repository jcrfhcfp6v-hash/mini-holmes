print("================================")
print(" SOCIAL MEDIA INTELLIGENCE")
print("================================")
u=input("Username (sin @): ").strip().lstrip("@")
if u:
 links={"TikTok":"https://www.tiktok.com/@"+u,"Instagram":"https://www.instagram.com/"+u,"GitHub":"https://github.com/"+u,"Reddit":"https://www.reddit.com/user/"+u,"YouTube":"https://www.youtube.com/@"+u}
 for name,url in links.items(): print(name+": "+url)
 with open("social_report.txt","w") as f:
  for name,url in links.items(): f.write(name+": "+url+"\n")
 print("Reporte guardado")
else: print("Usuario vacio")
input("ENTER para volver...")
