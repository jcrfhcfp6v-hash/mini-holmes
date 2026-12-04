import requests
d=input("[DOMAIN] > ")
r=requests.get("https://rdap.verisign.com/com/v1/domain/"+d,headers={"User-Agent":"MiniHolmes/3.0"},timeout=15)
print("STATUS:",r.status_code)
if r.status_code==200: print("DOMAIN:",r.json().get("ldhName"))
if r.status_code==200: print("DNS:",[x.get("ldhName") for x in r.json().get("nameservers",[])])
if r.status_code==200: print("EVENTS:",r.json().get("events",[]))
