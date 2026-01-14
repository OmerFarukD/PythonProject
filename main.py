print('Merhabalar bu yapay zeka eğitiminin birinci günü :D')

print("Merhabalar bu yapay zeka eğitiminin birinci günü :D")

#int
print(type(2+2))

# str
print(type('2+2'))

# SOLID
# DRY - Don t repeat yourself
# Değişken(Variable) : İlerleyen zamanlarda tekrar tekrar kullanmak istediğimiz değerleri RAM de saklama şeklidir.

# Değişken tanımlamada ->  takma isim = değer
# Değişken Kullanma -> takma isim

metin = 'STSL Şuan Lider Konumunda olan takım: Galatasaray dır..'

print(metin)
print(metin)
print(metin)
print(metin)
print(metin)


#Dinamik veriler ile çalışacağımız durumda değişken kavramı kullanılır.

# Statik veri
ad = 'Victor '
soyad = 'Osimhen'
age = 25
# 25 + 25
# Victor + Osimhen =
tam_ad =  ad + soyad
print(ad, soyad, age)
print(tam_ad)

#Dinamik veri
#name = input('Lütfen adınızı giriniz.')
#surname = input('Lütfen soyadınızı giriniz.')
#print(name, surname)


# Veri tipleri
# int : Tam sayılara karşılık gelir

sayi1 = 25
print(type(sayi1))

# float : Ondalıklı sayılara karşılık gelir.
sayi2 = 14.53
print(sayi2)
print(type(sayi2))

# liste : birden fazla veri tutan tiplerdir.
cities = ['İstanbul' , 'Ankara' , 'Sivas' , 'Malatya' , 'Adıyaman']
#            0            1          2         3           4
print(cities)

print(cities[0])
print(cities[1])
print(cities[2])

# sondaki veri
print(cities[-1])
print(cities[-2])

# Listeyi terse çevirmek için kullanılır.
print(cities[::-1])

print(len(cities))


