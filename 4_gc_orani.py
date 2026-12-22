#!/usr/bin/env python3

def gc_orani_hesapla(dizi):
    """DNA dizisinin GC yüzdesini döndürür."""
    if not dizi:
        return 0.0
    dizi = dizi.upper()
    return (dizi.count("G") + dizi.count("C")) / len(dizi) * 100


def main():
    dizi = input("DNA dizisi: ")
    print(gc_orani_hesapla(dizi))


if __name__ == "__main__":
    main()