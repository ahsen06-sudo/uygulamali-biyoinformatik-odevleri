dizi = "ATGCCG"
tamamlayici =dizi.translate(str.maketrans("ATGC", "TACG"))  
ters_tamamlayici = tamamlayici[::-1]

print("Orijinal:         5'",dizi,"3'")
print("Tamamlayıcı:      3'",tamamlayici,"5'")
print("Ters Tamamlayıcı: 5'",ters_tamamlayici,"3'")
