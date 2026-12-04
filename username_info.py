u=input("Username (sin @): ").strip().lstrip("@")
if u:
 print("TikTok: https://www.tiktok.com/@"+u)
 print("Instagram: https://www.instagram.com/"+u)
 print("GitHub: https://github.com/"+u)
 print("Reddit: https://www.reddit.com/user/"+u)
 print("YouTube: https://www.youtube.com/@"+u)
else:
 print("Usuario vacio")
input("ENTER para volver...")
