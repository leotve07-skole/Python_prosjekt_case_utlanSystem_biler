from utlan_bil import utlan_bil_system
from lagring import save, load
from ui import create_button, clear_screen, root

load()

def registrer_bil():
    clear_screen()
    utlan_bil_system.registrerbil()

def lan_bil():
    clear_screen()
    utlan_bil_system.lan_ut_bil()

def lever_bil():
    clear_screen()
    utlan_bil_system.lever_tilbake_bil()

def vis_bil():
    clear_screen()
    utlan_bil_system.vis_alle_ledige_biler()

create_button(registrer_bil, "Registrer bil", 20)
create_button(lan_bil, "Lån bil", 20)
create_button(lever_bil, "Lever bil", 20)
create_button(vis_bil, "Vis alle ledige biler", 20)
root.mainloop()