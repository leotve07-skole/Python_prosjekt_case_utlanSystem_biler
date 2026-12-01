from utlan_bil import utlan_bil_system
from lagring import save, load

load()

while True:
    kommando = input("Skriv 1 for registrer bil og 2 for å låne bil og 3 for å lever tilbake bil")
    
    match kommando:
        case "1":
            utlan_bil_system.registrerbil()
            save()
        case "2":
            utlan_bil_system.lan_ut_bil()
            save()
        case "3":
            utlan_bil_system.lever_tilbake_bil()
            save()
        case "4":
            utlan_bil_system.vis_alle_ledige_biler()
