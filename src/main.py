from utlan_bil import utlan_bil_system
from lagring import load
from ui import create_button, clear_screen, root, tk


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

def create_menu_options():
    clear_screen()
    top_bar = tk.Frame(root)
    top_bar.pack(side="top")
    create_button(registrer_bil, "Registrer bil", parent=top_bar, side="left")
    create_button(lan_bil, "Lån bil", width=80, parent=top_bar, side="left")
    create_button(lever_bil, "Lever bil", width=100, parent=top_bar, side="left")
    create_button(vis_bil, "Vis alle ledige biler", width=220, parent=top_bar, side="left")



if __name__ == "__main__":
    load()
    create_menu_options()
    root.mainloop()
