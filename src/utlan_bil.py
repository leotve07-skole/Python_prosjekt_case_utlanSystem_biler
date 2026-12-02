from datetime import date
from ui import create_input, create_button, create_text, root, clear_screen
import random
import time
import tkinter as tk

form_frame = tk.Frame(root)
form_frame.place(relx=0.5, rely=0.5, anchor="center")

class Utlanbil :
    def __init__(self):
        self.registrer_bil = {}
        self.lan_bil = {}
        self.drivstoff_pris = round(random.uniform(18.0, 26.5), 2)

    def registrerbil(self):
        clear_screen()
        form_frame = tk.Frame(root)
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        create_button(self.gå_tilbake_side, "Gå tilbake",  parent=form_frame)

        self.reg_nr = create_input(50, 10, "Skriv registreringsnummer i format (AB 12345)", parent=form_frame)
        self.merke = create_input(50, 10, "Skriv merke", parent=form_frame)
        self.modell = create_input(50, 10, "Skriv modell", parent=form_frame)
        self.km_avstand = create_input(50, 10, "Skriv kilometeravstand", parent=form_frame)
        self.bil_type = create_input(50, 10, "Skriv biltype", parent=form_frame)
        create_button(self.lagre_bil, "Send", parent=form_frame)
        root.update_idletasks()
        return self.registrer_bil
    def lan_ut_bil(self):
        clear_screen()
        form_frame = tk.Frame(root)
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        create_button(self.gå_tilbake_side, "Gå tilbake",  parent=form_frame)
        self.lan_reg_bil = create_input(50, 10, "Skriv registreringsnummer til bilen du skal låne i format (AB 12345)", parent=form_frame)
        create_text(f"Skriv peridoen du skal låne bilen. Du kan låne fra {date.today()}.", 2, parent=form_frame)

        self.dato_fra = create_input(50, 10, "Skriv en dato fra da du skal låne i format (yyyy.mm.dd)", parent=form_frame)
        self.dato_til = create_input(50, 10, "Skriv en dato til når du skal levere bilen tilbake i format (yyyy.mm.dd)", parent=form_frame)

        self.navn = create_input(50, 10, "Skriv navnet ditt", parent=form_frame)

        create_button(self.lagre_lan, "Send", parent=form_frame)
        root.update_idletasks()
    def lever_tilbake_bil(self):
        clear_screen()
        form_frame = tk.Frame(root)
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        create_button(self.gå_tilbake_side, "Gå tilbake",  parent=form_frame)

        if not self.lan_bil: 
            create_text("Det er ingen biler er levere", 30)
            for reg_nr in self.registrer_bil:
                self.registrer_bil[reg_nr]["lanes_av"] = ""
            return
        self.lever_bil = create_input(50, 10, "Skriv registreringsnummer til bilen du skal levere tilbake", parent=form_frame)
        self.distanse_kjort = create_input(50,10,"Hvor lang distanse i KM har du kjørt imens du har lånt bilen?", parent=form_frame)
        create_button(self.lagre_levering, "Send", parent=form_frame)
        root.update_idletasks()

    def vis_alle_ledige_biler(self):
        clear_screen()
        form_frame = tk.Frame(root)
        form_frame.place(relx=0.5, rely=0.5, anchor="center")

        create_button(self.gå_tilbake_side, "Gå tilbake",  parent=form_frame)
        ledige = {
            reg_nr: info
            for reg_nr, info in self.registrer_bil.items()
            if info.get("lanes_av") == "Bilen er ledig og ingen laner den."
        }
        create_text(f"{ledige}",120)
        root.update_idletasks()
    def lagre_bil(self):
        from main import create_menu_options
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
        time.sleep(1)
        create_menu_options()
    def lagre_lan(self):
        from main import create_menu_options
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
        time.sleep(1)
        create_menu_options()
    def lagre_levering(self):
        from main import create_menu_options
        from lagring import save
        lever_bil_dict = self.registrer_bil[self.lever_bil.get()]

        del self.lan_bil[self.lever_bil.get()]
        lever_bil_dict["lanes_av"] = "Bilen er ledig og ingen laner den."

        lever_bil_dict["kilometeravstand"] = f"{km:,} KM".replace(",", " ") if (km := (int(lever_bil_dict["kilometeravstand"].replace(" ", "").replace("KM", "")) + int(self.distanse_kjort.get()))) >= 100000 else f"{km:,} KM".replace(",", " ").strip()

        distanse_kostnad = (int(self.distanse_kjort.get()) / 10) * self.registrer_bil[self.lever_bil.get()]["forbruk"] * self.drivstoff_pris

        create_text(f"Drivstoff kostnad på lånt bil: {distanse_kostnad:.2f} kr", 20)
        save()
        time.sleep(1)
        create_menu_options()
    def gå_tilbake_side(self):
        from main import create_menu_options
        clear_screen()
        create_menu_options()
utlan_bil_system = Utlanbil()

   
    
    
