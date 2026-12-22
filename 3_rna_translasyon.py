#!/usr/bin/env python3

def rna_cevir(dizi):
    """RNA dizisini amino asit dizisine çevirir."""
    bazlar = "UCAG"
    aminoasitler = "FFLLSSSSYY**CC*WLLLLPPPPHHQQRRRRIIIMTTTTNNKKSSRRVVVVAAAADDEEGGGG"
    kodonlar = [a + b + c for a in bazlar for b in bazlar for c in bazlar]
    tablo = dict(zip(kodonlar, aminoasitler))

    dizi = dizi.upper()
    protein = ""
    for i in range(0, len(dizi) - 2, 3):
        aminoasit = tablo[dizi[i:i+3]]
        if aminoasit == "*":
            break
        protein += aminoasit
    return protein


def main():
    dizi = input("RNA dizisi: ")
    print(rna_cevir(dizi))


if __name__ == "__main__":
    main()