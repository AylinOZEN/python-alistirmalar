print()
print("BAŞARISIZ GİRİŞ DENEMELERİ")
print()
basarisiz_giris_sayaci = 0
with open("ornek_girisler.log","r") as ornek_giris_dosyasi:
    for kayit in ornek_giris_dosyasi:
        parcalanmis_kayit = kayit.split()
        if parcalanmis_kayit[4] == "FAILED":
            basarisiz_giris_sayaci = basarisiz_giris_sayaci + 1
            print(parcalanmis_kayit)
print("Başarısız Girişler: " + str(basarisiz_giris_sayaci))
print()        

