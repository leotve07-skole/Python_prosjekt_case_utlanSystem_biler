from utlan_bil import utlan_bil_system
import json
import os
# ---
project_dir = os.getcwd()
data_folder = os.path.join(project_dir, "..", "data")

file_path = os.path.join(data_folder, "data.json")
#Koden over er inspirert av google AI ^

def load():
    if os.path.exists(file_path):
        with open(file_path, "r", encoding="utf-8" )as file:
            data = json.load(file)
            utlan_bil_system.registrer_bil = data.get("registrerte_biler", {})
            utlan_bil_system.lan_bil = data.get("lante_biler", {})

            

    
def save():
    data_to_save = {
    "registrerte_biler": utlan_bil_system.registrer_bil,
    "lante_biler": utlan_bil_system.lan_bil,
}
    with open(file_path, "w", encoding="utf-8") as file:
        json.dump(data_to_save, file, indent=2)
    