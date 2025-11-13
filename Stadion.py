class Stadion:
    def __init__(self,stadion:str,varos:str,csap_szam:int,elso_mer,utolso_mer):
        self.stadion=stadion
        self.varos=varos
        self.csap_szam=csap_szam
        self.elso_mer=elso_mer
        self.utolso_mer=utolso_mer
    def __str__(self):
        return f"{ self.stadion},{self.varos},{ self.csap_szam},{ self.elso_mer},{self.utolso_mer},"

