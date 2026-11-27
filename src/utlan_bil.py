class Utlanbil :
   def __init__(self):
    self.reg_nummer = input("Skriv registreringsnummer : ")
    self.registrer_bil = {
        self.reg_nummer: {
        "merke" : input("Skriv merke : "),
        "modell" : input("Skriv modell: "),
        "kilometeravstand" : input("Skriv kilometeravstand : "),
        "biltype" : input("Skriv biltype : "),
        }
        }

    def registrerbil(self):

        return self.registrer_bil
    
registrer_bil = Utlanbil()

registrer_bil.registrer_bil()