from utlan_bil import Utlanbil
import json
import os
#Fått av google AI 
project_dir = os.getcwd()
data_folder = os.path.join(project_dir, "..", "data")

file_path = os.path.join(data_folder, "data.json")
#Fått av google AI ^

registrer_bil = Utlanbil().registrerbil()

with open(file_path, "w", encoding="utf-8") as f:
    json.dump(registrer_bil, f, indent=2)