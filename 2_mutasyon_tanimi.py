 #!/usr/bin/env python3

def mutasyonlari_belirle(referans, ornek):
    """Hizalanmış iki DNA dizisindeki değişimleri döndürür."""
    if len(referans) != len(ornek):
        return None

    mutasyonlar = []
    ciftler = zip(referans.upper(), ornek.upper())
    for konum, (r, o) in enumerate(ciftler, start=1):
        if r != o:
            mutasyonlar.append({"konum": konum, "referans": r, "alternatif": o})
    return mutasyonlar


def main():
    referans = input("Referans DNA dizisi: ")
    ornek = input("Örnek DNA dizisi: ")
    print(mutasyonlari_belirle(referans, ornek))


if __name__ == "__main__":
    main()   