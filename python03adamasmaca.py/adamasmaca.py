import random
kelimeler=["elma","araba","bilgisayar","python","kitap"]
kelime=random.choice(kelimeler)
tahmin_edilen_harfler=[]
hak=6
print("Adam Asmaca Oyununa Hoş Geldin!")
while hak>0
    gizli_kelime=""
    for harf in kelime:
        if harf in tahmin_edilen_harfler:
            gizli_kelime+=harf+" "
        else:
            gizli_kelime+="_ "
print("\nKelime:", gizli_kelime)

tahmin=input("Bir harf giriniz: ").lower()
if tahmin in tahmin_edilen_harfler:
    print("Bu harfi zaten denedin")
    continue 
tahmin_edilen_harfler.append("tahmin")
if tahmin in kelime:
    print("Doğru tahmin!")
else:
    print("Yanlış tahmin!")
    hak-=1
    print("Kalan hak: ", hak)
if all(harf in tahmin_edilen_harfler for harf in kelime):
    print("\nTebrikler kelimeyi bildin!", kelime)
    break 
else:
    print("Kaybettin!", kelime)

