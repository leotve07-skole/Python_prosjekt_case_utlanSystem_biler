from datetime import date
import random
class Utlanbil :
    def __init__(self):
        self.registrer_bil = {}
        self.lan_bil = {}
        self.drivstoff_pris = round(random.uniform(18.0, 26.5), 2)

    def registrerbil(self):
        reg_nr = input("Skriv registreringsnummer i format (AB 12345): ").upper().replace(" ", "")
        self.registrer_bil[reg_nr] =  {
        "merke" : input("Skriv merke : ").upper(),
        "modell" : input("Skriv modell: ").upper(),
        "kilometeravstand" : f"{km:,} KM".replace(",", " ").strip() if int(km := int(input("Skriv kilometeravstand : "))) >= 100000 else f"{km:,} KM".replace(",", " ").strip(),
        "biltype" : input("Skriv biltype : "),
        "forbruk" : round(random.uniform(0.45, 0.85), 2),
        "lane_historikk" : {}
        }
        return self.registrer_bil
    def lan_ut_bil(self):
        lan_reg_bil = input("Skriv registreringsnummer til bilen du skal låne : ").upper().replace(" ", "")
        print(f"Skriv peridoen du skal låne bilen. Du kan låne fra {date.today()}.")

        dato_fra = input("Skriv en dato fra da du skal låne i format (yyyy.mm.dd)").split(".") 
        dato_til = input("Skriv en dato til når du skal levere bilen tilbake i format (yyyy.mm.dd)").split(".")

        dato_fra_til = f"{date(int(dato_fra[0]), int(dato_fra[1]), int(dato_fra[2]))} - {date(int(dato_til[0]),int(dato_til[1]),int(dato_til[2]))}"  
        
        self.lan_bil[lan_reg_bil] = {
          f"ansatt_{(navn := input("Skriv navn : "))}" : self.registrer_bil[lan_reg_bil],
          "periode" : dato_fra_til       
       }
        self.registrer_bil[lan_reg_bil]["lanes_av"] = f"Bilen lanes av {navn}. Fra dato {dato_fra_til}"
        self.registrer_bil[lan_reg_bil]["lane_historikk"][navn] = f"{dato_fra_til}"
        
    def lever_tilbake_bil(self):
        if not self.lan_bil: 
            print("Det er ingen biler er levere")
            lever_bil_dict["lanes_av"] = ""
            return

        lever_bil = input("Skriv registreringsnummer til bilen du skal levere tilbake : ").upper().replace(" ", "")
        distanse_kjort = int(input("Hvor lang distanse i KM har du kjørt imens du har lånt bilen?"))
        lever_bil_dict = self.registrer_bil[lever_bil]

        del self.lan_bil[lever_bil]
        lever_bil_dict["lanes_av"] = "Bilen er ledig og ingen laner den."

        lever_bil_dict["kilometeravstand"] = f"{km:,} KM".replace(",", " ") if (km := (int(lever_bil_dict["kilometeravstand"].replace(" ", "").replace("KM", "")) + distanse_kjort)) >= 100000 else f"{km:,} KM".replace(",", " ").strip()

        distanse_kostnad = (distanse_kjort / 10) * self.registrer_bil[lever_bil]["forbruk"] * self.drivstoff_pris

        print(f"Drivstoff konstnad på lånt bil: {distanse_kostnad:.2f} kr")
    def vis_alle_ledige_biler(self):
        ledige = {
            reg_nr: info
            for reg_nr, info in self.registrer_bil.items()
            if not info.get("lanes_av")
        }
        print(ledige)
utlan_bil_system = Utlanbil()

   
    
    
