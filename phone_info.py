import phonenumbers as p; from phonenumbers import geocoder,carrier; n=p.parse(input("Numero: "), "MX"); print("Pais:",geocoder.country_name_for_number(n,"es")); print("Region:",geocoder.description_for_number(n,"es")); print("Compania:",carrier.name_for_number(n,"es"))
from phonenumbers import timezone
print("TIPO:",{0:"FIJA",1:"MOVIL",2:"FIJA O MOVIL",3:"TOLL FREE",6:"VOIP"}.get(p.number_type(n),"OTRO"))
print("ZONA HORARIA:",timezone.time_zones_for_number(n))
print("CODIGO PAIS:", "+"+str(n.country_code))
print("FORMATO NACIONAL:",p.format_number(n,p.PhoneNumberFormat.NATIONAL))
print("POSIBLE:",p.is_possible_number(n))
