from datetime import date
class Utlanbil :
    def __init__(self):
        self.registrer_bil = {}
        self.lan_bil = {}

    def registrerbil(self):
        reg_nr = input("Skriv registreringsnummer i format (AB 12345): ").strip().upper().replace(" ", "")
        self.registrer_bil[reg_nr] =  {
        "merke" : input("Skriv merke : ").strip().upper(),
        "modell" : input("Skriv modell: ").strip().upper(),
        "kilometeravstand" : f"{km[0:3]} {km[3:7]} km".strip().upper() if int(km := input("Skriv kilometeravstand : ")) >= 100000 else f"{km[0:2]} {km[2:5]} km".strip().upper(),
        "biltype" : input("Skriv biltype : "),
        }
        return self.registrer_bil
    def lan_ut_bil(self):
        lan_reg_bil = input("Skriv registreringsnummer til bilen du skal låne: ").strip().upper()
        print(f"Skriv peridoen du skal låne bilen. Du kan låne fra {date.today()}.")
        f"{(dato_fra := input("Skriv en dato fra da du skal låne i format (yyyy.mm.dd)").split("."), dato_til := input("Skriv en dato til når du skal levere bilen tilbake i format (yyyy.mm.dd)").split("."))}"
        print(lan_reg_bil)
        self.lan_bil[lan_reg_bil] = {
          f"ansatt_{input("Skriv navn : ")}" : self.registrer_bil[lan_reg_bil],
          "periode" : f"{date(int(dato_fra[0]), int(dato_fra[1]), int(dato_fra[2]))} - {date(int(dato_til[0]),int(dato_til[1]),int(dato_til[2]))}"
                            
       }
utlan_bil_system = Utlanbil()

   
    
    
