

# print("Log analizi başlıyor")

# ornek_girisler = open("ornek_girisler.log","r") # dosyayı okuma moduyla açar

# icerik_okuma = ornek_girisler.read() # dosyayı okur

# print(icerik_okuma)

# ornek_girisler.close() # acılan dosyayı kapatır

######################################################################################################################################################

# with open("ornek_girisler.log", "r") as ornek_giris_dosyasi: # dosyayı okuma (r) modunda açar ve ornek_giris_dosyasi degiskenine atar.
#     veriler = ornek_giris_dosyasi.read() # ornek_giris_dosyasi'nı okur. bunu veriler degiskeninde tutar 
# # print(veriler) 

# # print("-------------------------------------------------------")

# kayitlar = veriler.splitlines()  ### splitlines(): Metni satır sonlarından ayırıp her satırı listenin bir elemanı yapar. (her satır ayrı ayrı liste elemanı olur.)
# kayit_uzunluk = len(kayitlar)

# print(kayitlar)
# print("-------------------------------------------------------")
# print(kayitlar[0])
# print("-------------------------------------------------------")
# print(f"kayıt uzunluk: {kayit_uzunluk}")

######################################################################################################################################################

# parcalanmis_kayit_1 = kayitlar[0].split()   ### split(): Metni varsayılan olarak boşluk, sekme ve satır sonlarından ayırıp parçaları listeye dönüştürür. (her kelime ayrı ayrı liste elemanı olur.)
# print(parcalanmis_kayit_1)
# print("--------------------------------------------------")
# kayit_1 =(f"Tarih: {parcalanmis_kayit_1[0]} \nSaat: {parcalanmis_kayit_1[1]} \nKullanıcı Adı: {parcalanmis_kayit_1[2]} \nIP adresi: {parcalanmis_kayit_1[3]} \nGiriş sonucu: {parcalanmis_kayit_1[4]}")
# print(kayit_1)
# print("--------------------------------------------------")

######################################################################################################################################################

# for kayit in kayitlar:        ### kayitlar listesindeki kayıtları sırayla al; her turda aldığın kayda kayit adıyla eriş.
#     parcalanmis = kayit.split()
#     print(f"tarih: {parcalanmis[0]}, saat: {parcalanmis[1]}, kullanıcı adı: {parcalanmis[2]}, ıp adresi: {parcalanmis[3]}, giriş sonucu: {parcalanmis[4]}")

# print("kayıtlar gösterildi")

#######################################################################################################################################################

with open("ornek_girisler.log","r") as ornek_giris_dosyasi:
    for kayit in ornek_giris_dosyasi:
        print(kayit.strip())
print("kayıtlar gösterildi")
