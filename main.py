import random

class Osoba:
    def __init__(self, jmeno, vek):
        self.jmeno = jmeno
        self.vek = vek

    def predstav_se(self):
        print(f"Ahoj, jmenuji se {self.jmeno} a je mi {self.vek} let.")

    def denni_cinnost(self):
        pass 


class Student(Osoba):
    def __init__(self, jmeno, vek, trida):
        super().__init__(jmeno, vek)
        self.trida = trida

    def studovat(self):
        prisel = random.choice([True, False])
        if prisel:
            print(f"{self.jmeno} ze třídy {self.trida} dnes dorazil/a do školy a pilně studuje.")
        else:
            print(f"{self.jmeno} ze třídy {self.trida} dnes chybí - asi zaspal(a)!")

    def denni_cinnost(self):
        self.studovat()


class Zamestnanec(Osoba):
    def __init__(self, jmeno, vek, platova_trida):
        super().__init__(jmeno, vek)
        self.platova_trida = platova_trida

    def pracovat(self):
        print(f"{self.jmeno} z platové třídy {self.platova_trida} dnes pracuje.")

    def denni_cinnost(self):
        return super().denni_cinnost()


class Ucitel(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, predmet):
        super().__init__(jmeno, vek, platova_trida)
        self.predmet = predmet

    def hodnotit_vyuku(self):
        prisny = random.choice([True, False])
        if prisny:
            print(f"Učitel {self.jmeno} dnes učí {self.predmet} a je přísný - dává test!")
        else:
            print(f"Učitel {self.jmeno} dnes učí {self.predmet} a je hodný - jen opakuje látku.")

    def denni_cinnost(self):
        self.pracovat()
        self.hodnotit_vyuku()


class Sekretarka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, oddeleni):
        super().__init__(jmeno, vek, platova_trida)
        self.oddeleni = oddeleni

    def organizovat_schuzky(self):
        uspesne = random.choice([True, False])
        if uspesne:
            print(f"Sekretářka {self.jmeno} z oddělení {self.oddeleni} úspěšně naplánovala všechny schůzky.")
        else:
            print(f"Sekretářka {self.jmeno} z oddělení {self.oddeleni} má v rozvrhu zmatek!")

    def denni_cinnost(self):
        self.pracovat()
        self.organizovat_schuzky()


class Kuchar(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, kuchyne):
        super().__init__(jmeno, vek, platova_trida)
        self.kuchyne = kuchyne

    def pripravit_menu(self):
        kvalita = random.choice(["vynikající", "průměrné", "nepoživatelné"])
        print(f"Kuchař {self.jmeno} z kuchyně {self.kuchyne} dnes připravil {kvalita} menu.")

    def denni_cinnost(self):
        self.pracovat()
        self.pripravit_menu()


class Uklizecka(Zamestnanec):
    def __init__(self, jmeno, vek, platova_trida, smena):
        super().__init__(jmeno, vek, platova_trida)
        self.smena = smena

    def naplanovat_uklid(self):
        kvalita = random.choice(["skvělý", "dostačující", "nedbalý"])
        print(f"Uklízečka {self.jmeno} ve směně {self.smena} odvedla {kvalita} úklid.")

    def denni_cinnost(self):
        self.pracovat()
        self.naplanovat_uklid()


def den_ve_skole(osoby):
    for osoba in osoby:
        osoba.predstav_se()
        osoba.denni_cinnost()
        print("-" * 60)


if __name__ == "__main__":
    osoby = [
        Student("Petr", 16, "2.B"),
        Ucitel("Novák", 45, "12", "matematiku"),
        Sekretarka("Anna", 38, "11", "studijní oddělení"),
        Kuchar("Josef", 50, "10", "školní jídelna"),
        Uklizecka("Marie", 60, "10", "odpolední")
    ]

    den_ve_skole(osoby)
