import random
from adamasmaca_kelimeleri import kelimeler
from adamasmaca_ASCII import asamalar

print("Adam Asmaca oyununa hoşgeldiniz!!")
can=6
secilen_kelime=random.choice(kelimeler)

bosluk=""
kelime_uzunlugu=len(secilen_kelime)
for pozisyon in range(kelime_uzunlugu):
    bosluk += "_"
print(bosluk)

oyun_sonu= False
dogru_harfler=[]

while not oyun_sonu:
  print(f"*************** {can}/6 canınız kaldı ******************")
  tahmin=input("bir harf tahmin edin : ").lower()
  if tahmin in dogru_harfler:
      print(f"bu harfi daha önce tahmin ettiniz")

  goruntu=""
  for harf in secilen_kelime:
    if harf == tahmin:
        goruntu+=harf
        dogru_harfler.append(tahmin)

    elif harf in dogru_harfler:
        goruntu+=harf
    else:
        goruntu+= "_"

  print(goruntu)

  if tahmin not in secilen_kelime:
      can-=1
      print(f"tahmin ettiğiniz harf {tahmin} bu kelimede yok, bir can kaybettiniz")
      if can==0:
        oyun_sonu=True
        print(f"üzgünüm kaybettiniz doğru kelime {secilen_kelime} olucaktı")


  if "_" not in goruntu:
      oyun_sonu=True
      print("doğru kelimeyi buldunuz, kazandınız tebriklerr!!")

  print(asamalar[can])

