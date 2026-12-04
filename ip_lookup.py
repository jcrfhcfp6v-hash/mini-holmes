import requests
ip=input("[IP ADDRESS] > ")
d=requests.get("https://ipwho.is/"+ip).json()
print(d)
