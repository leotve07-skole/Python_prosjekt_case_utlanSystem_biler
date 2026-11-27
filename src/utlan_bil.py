import random
from datetime import date
class Utlanbil :
    def __init__(self):
        self.registrer_bil = {}
        self.lan_bil = {}

    def registrerbil(self):
        self.registrer_bil =  {
        input("Skriv registreringsnummer : "): {
        "merke" : input("Skriv merke : "),
        "modell" : input("Skriv modell: "),
        "kilometeravstand" : input("Skriv kilometeravstand : "),
        "biltype" : input("Skriv biltype : "),
        }
    }
        return self.registrer_bil
    def lan_ut_bil(self):
        lan_reg_bil = input("Skriv registreringsnummer til bilen du skal låne: ")
        f"Skriv peridoen du skal låne bilen. Du kan låne fra {date.today()}. {(dato_fra := input("Skriv en dato fra da du skal låne i format (yyyy.mm.dd)").split("."), dato_til := input("Skriv en dato til når du skal levere bilen tilbake i format (yyyy.mm.dd)").split("."))}"
        print(lan_reg_bil)
        self.lan_bil = {
          f"Ansatt : {input("Skriv navn : ")}" : self.registrer_bil[lan_reg_bil],
          "periode" : f"{date(int(dato_fra[0]), int(dato_fra[1]), int(dato_fra[2]))} - {date(int(dato_til[0]),int(dato_til[1]),int(dato_til[2]))}"
                            
       }
utlan_bil_system = Utlanbil()

   
    
    
