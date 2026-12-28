dizi = "ATGCCG"
tamamlayici =dizi.translate(str.maketrans("ATGC", "TACG"))  
ters_tamamlayici = tamamlayici[::-1]

print("Orijinal:         5'",dizi,"3'")
print("Tamamlayıcı:      3'",tamamlayici,"5'")
print("Ters Tamamlayıcı: 5'",ters_tamamlayici,"3'")

#!/usr/bin/env python3

def ters_kompliment(dizi):
    """DNA dizisinin ters komplementini döndürür."""
    tamamlayici = dizi.upper().translate(str.maketrans("ATGC", "TACG"))
    return tamamlayici[::-1]


def main():
    dizi = input("DNA dizisi: ")
    print(ters_kompliment(dizi))


if __name__ == "__main__":
    main()
