import random
karakterler = "+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
uzunluk = int(input ("Şifrenizin kaç karakter olmasını istersiniz"))
sifre = ""
for i in range (uzunluk):
    sifre +=random.choice(karakterler)
print (sifre)
