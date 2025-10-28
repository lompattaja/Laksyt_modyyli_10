# Tehtävät 1 ja 2: Hissi- ja Talo-luokat
# Tehtävän 1 osuus - Hissi-luokka
class Hissi:
    def __init__(self, alin, ylin):
        self.alin = alin
        self.ylin = ylin
        self.nykyinen = alin

    def kerros_ylos(self):
        if self.nykyinen < self.ylin:
            self.nykyinen += 1
            print(f"Hissi on kerroksessa {self.nykyinen}")
        else:
            print("Hissi on ylimmässä kerroksessa.")

    def kerros_alas(self):
        if self.nykyinen > self.alin:
            self.nykyinen -= 1
            print(f"Hissi on kerroksessa {self.nykyinen}")
        else:
            print("Hissi on jo alimmassa kerroksessa.")

    def siirry_kerrokseen(self, kohdekerros):
        if kohdekerros < self.alin or kohdekerros > self.ylin:
            print(f"Kohde ei ole sallittu. Sallitut kerrokset: {self.alin}-{self.ylin}")
            return

        print(f"Hissi lähtee kerroksesta {self.nykyinen}")
        while self.nykyinen < kohdekerros:
            self.kerros_ylos()
        while self.nykyinen > kohdekerros:
            self.kerros_alas()
        print("Saavuttiin kohdekerrokseen.")


# Tehtävän 2 osuus - Talo-luokka
class Talo:
    def __init__(self, alin_k, ylin_k, hissien_lkm):
        self.alin_k = alin_k
        self.ylin_k = ylin_k
        self.hissien_lkm = hissien_lkm
        # Luodaan hissit listaan
        self.hissit = []
        for i in range(hissien_lkm):
            hissi = Hissi(alin_k, ylin_k)
            self.hissit.append(hissi)

    def aja_hissia(self, hissi_numero, kohdekerros):
        # Tarkistetaan että hissin numero on validi (hissit numeroitu 0:sta alkaen)
        if 0 <= hissi_numero < self.hissien_lkm:
            print(f"\n--- Ajetaan hissiä {hissi_numero} ---")
            self.hissit[hissi_numero].siirry_kerrokseen(kohdekerros)
        else:
            print(
                f"Virhe: Hissiä numero {hissi_numero} ei ole. Talossa on {self.hissien_lkm} hissiä (numerot 0-{self.hissien_lkm - 1}).")

    def palohalytys(self):
        print("\n🚨🚨🚨 PALOHÄLYTYS! 🚨🚨🚨")
        print("Kaikki hissit siirtyvät pohjakerrokseen!")
        for i in range(self.hissien_lkm):
            print(f"\n--- Hissi {i} siirtyy pohjakerrokseen ---")
            self.hissit[i].siirry_kerrokseen(self.alin_k)


def main():
    # Testataan ensin pelkkää hissiä (tehtävä 1)
    print("=== Tehtävä 1: Hissin testaus ===")
    h = Hissi(0, 10)
    print("Siirrytään kerrokseen 6")
    h.siirry_kerrokseen(6)
    print("\nSiirrytään alimpaan kerrokseen")
    h.siirry_kerrokseen(h.alin)

    # Testataan Talo-luokkaa (tehtävä 2)
    print("\n\n=== Tehtävä 2: Talon ja hissien testaus ===")
    # Luodaan talo: kerrokset 0-8, 3 hissiä
    talo = Talo(0, 8, 3)
    print(f"Luotiin talo: kerrokset {talo.alin_k}-{talo.ylin_k}, {talo.hissien_lkm} hissiä")

    # Ajetaan eri hisseillä
    talo.aja_hissia(0, 5)  # Hissi 0 kerrokseen 5
    talo.aja_hissia(1, 7)  # Hissi 1 kerrokseen 7
    talo.aja_hissia(2, 3)  # Hissi 2 kerrokseen 3

    # Ajetaan samalla hissillä uudelleen
    talo.aja_hissia(0, 2)  # Hissi 0 takaisin kerrokseen 2

    # Testataan virheellinen hissin numero
    talo.aja_hissia(5, 4)  # Ei ole hissiä numero 5

    # Tehtävä 3: Palohälytys
    print("\n\n=== Tehtävä 3: Palohälytys ===")
    print("Hissit ovat eri kerroksissa ennen palohälytystä:")
    print(f"Hissi 0: kerros {talo.hissit[0].nykyinen}")
    print(f"Hissi 1: kerros {talo.hissit[1].nykyinen}")
    print(f"Hissi 2: kerros {talo.hissit[2].nykyinen}")

    # Käynnistetään palohälytys
    talo.palohalytys()

    print("\nPalohälytyksen jälkeen kaikki hissit ovat pohjakerroksessa:")
    for i in range(talo.hissien_lkm):
        print(f"Hissi {i}: kerros {talo.hissit[i].nykyinen}")


if __name__ == "__main__":
    main()