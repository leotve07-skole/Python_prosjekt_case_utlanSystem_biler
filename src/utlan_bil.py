from datetime import date
from ui import create_input, create_button, create_text
import random
class Utlanbil :
    def __init__(self):
        self.registrer_bil = {}
        self.lan_bil = {}
        self.drivstoff_pris = round(random.uniform(18.0, 26.5), 2)

    def registrerbil(self):
        self.reg_nr = create_input(50, 10, "Skriv registreringsnummer i format (AB 12345)")
        self.merke = create_input(50, 10, "Skriv merke")
        self.modell = create_input(50, 10, "Skriv modell")
        self.km_avstand = create_input(50, 10, "Skriv kilometeravstand")
        self.bil_type = create_input(50, 10, "Skriv biltype")
        create_button(self.lagre_bil, "Send", 20)

        return self.registrer_bil
    def lan_ut_bil(self):
        self.lan_reg_bil = create_input(50, 10, "Skriv registreringsnummer til bilen du skal låne i format (AB 12345)")
        create_text(f"Skriv peridoen du skal låne bilen. Du kan låne fra {date.today()}.", 20)

        self.dato_fra = create_input(50, 10, "Skriv en dato fra da du skal låne i format (yyyy.mm.dd)")
        self.dato_til = create_input(50, 10, "Skriv en dato til når du skal levere bilen tilbake i format (yyyy.mm.dd)")

        self.navn = create_input(10, 10, "Skriv navnet ditt")

        create_button(self.lagre_lan, "Send", 20)
        
    def lever_tilbake_bil(self):
        if not self.lan_bil: 
            create_text("Det er ingen biler er levere", 30)
            for reg_nr in self.registrer_bil:
                self.registrer_bil[reg_nr]["lanes_av"] = ""
            return

        self.lever_bil = create_input(50, 10, "Skriv registreringsnummer til bilen du skal levere tilbake")
        self.distanse_kjort = create_input(50,10,"Hvor lang distanse i KM har du kjørt imens du har lånt bilen?")
        create_button(self.lagre_levering, "Send", 20)

    def vis_alle_ledige_biler(self):
        ledige = {
            reg_nr: info
            for reg_nr, info in self.registrer_bil.items()
            if info.get("lanes_av") == "Bilen er ledig og ingen laner den."
        }
        create_text(f"{ledige}",120)

    def lagre_bil(self):
        from lagring import save
        self.registrer_bil[self.reg_nr.get()] = {
            "merke" : self.merke.get(),
            "modell": self.modell.get(),
            "kilometeravstand": self.km_avstand.get(),
            "biltype": self.bil_type.get(),
            "forbruk": round(random.uniform(0.45, 0.85), 2),
            "lane_historikk" : {}
        }
        save()
    def lagre_lan(self):
        from lagring import save
        dato_fra = self.dato_fra.get().split(".")
        dato_til = self.dato_til.get().split(".")
        self.dato_fra_til = f"{date(int(dato_fra[0]), int(dato_fra[1]), int(dato_fra[2]))} - {date(int(dato_til[0]),int(dato_til[1]),int(dato_til[2]))}"  
        self.registrer_bil[self.lan_reg_bil.get()]["lanes_av"] = f"Bilen lanes av {self.navn.get()}. Fra dato {self.dato_fra_til}"
        self.registrer_bil[self.lan_reg_bil.get()]["lane_historikk"][self.navn.get()] = f"{self.dato_fra_til}"
        self.lan_bil[self.lan_reg_bil.get()] = {
            f"ansatt_{self.navn.get()}" : self.registrer_bil[self.lan_reg_bil.get()],
            "periode" : self.dato_fra_til  
        }
        save()
    def lagre_levering(self):
        from lagring import save
        lever_bil_dict = self.registrer_bil[self.lever_bil.get()]

        del self.lan_bil[self.lever_bil.get()]
        lever_bil_dict["lanes_av"] = "Bilen er ledig og ingen laner den."

        lever_bil_dict["kilometeravstand"] = f"{km:,} KM".replace(",", " ") if (km := (int(lever_bil_dict["kilometeravstand"].replace(" ", "").replace("KM", "")) + int(self.distanse_kjort.get()))) >= 100000 else f"{km:,} KM".replace(",", " ").strip()

        distanse_kostnad = (int(self.distanse_kjort.get()) / 10) * self.registrer_bil[self.lever_bil.get()]["forbruk"] * self.drivstoff_pris

        create_text(f"Drivstoff kostnad på lånt bil: {distanse_kostnad:.2f} kr", 20)
        save()
utlan_bil_system = Utlanbil()

   
    
    
