
class Bil :
    def __init__(self, reg_nr, km_avstand):
        self.reg_nr = reg_nr
        self.km_avstand = km_avstand
    
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilomter kan ikke være negativ")
        return round(km * 22)
class Elbil(Bil):
    def __init__(self, reg_nr, km_avstand):
        super().__init__(reg_nr, km_avstand)
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilomter kan ikke være negativ")
        return round(km * 9)

class Varebil(Bil):
    def __init__(self, reg_nr, km_avstand):
        super().__init__(reg_nr, km_avstand)
    def beregn_kostnad(self, km):
        if km < 0:
            raise ValueError("Kilomter kan ikke være negativ")
        return round(km * 25)
   
    
    
