from datetime import date
class Bil :
    def __init__(self, reg_nr, km_avstand):
        self.reg_nr = reg_nr
        self.km_avstand = km_avstand
    
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilometer kan ikke være negativ")
        return round(km * 22)
class Elbil(Bil):
    def __init__(self, reg_nr, km_avstand):
        super().__init__(reg_nr, km_avstand)
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilometer kan ikke være negativ")
        return round(km * 9)

class Varebil(Bil):
    def __init__(self, reg_nr, km_avstand):
        super().__init__(reg_nr, km_avstand)
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilometer kan ikke være negativ")
        return round(km * 25)
   
def valider_reg_nr(tekst):
    tekst = tekst.strip().replace(" ", "")
    if not tekst[0:2].isalpha() or not tekst[2:].isdigit() or not len(tekst ) == 7:
        raise ValueError("Registrerings nummer må være i format AB 12345")
    return tekst
def lag_dato(tekst):
    tekst.replace(" ", "")
    deler = tekst.split(".")
    if not len(deler) == 3:
        raise ValueError("Dato må være i format ÅÅÅÅ.MM:DD")
    return date(int(deler[0]), int(deler[1]), int(deler[2]))