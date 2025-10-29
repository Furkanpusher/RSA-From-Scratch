# Asimetrik bir şifrelemedir
# 1 private 1 de public key olcak her bir kişi için
# Alice boba gizli mesaj göndercek olsun

# E(Bob_Public, Message) = C    D(Bob_Private, C) = Message
# bu algoritmada her şey asal sayılar ve mod işlemi ile alakalı

import random
import math 

def is_prime(number):
    if number < 2:
        return False
    for i in range(2, number // 2 + 1): 
        if number % i == 0:
            return False    
    return True

def generate_prime(min, max): 
    prime = random.randint(min, max)
    while not is_prime(prime): 
        prime = random.randint(min, max)
    # random sayı gelene kadar random sayı üretiyoruz en kolayı bu gibi 
    return prime


def ters_mod(a, m): # Genişletilmiş Öklid
    
    m0, x0, x1 = m, 0, 1
    
    # EBOB(a, m) = 1 kontrolü
    if m == 1:
        return 0

    while a > 1:
        # Bölme işlemi
        q = a // m  # bölüm
        t = m       # m'i geçici olarak sakla
        
        # Kalanı bul
        m = a % m
        a = t
        
        # x ve y değerlerini güncelle
        t = x0
        x0 = x1 - q * x0
        x1 = t
        
    # x1 negatif olabilir. Modüler tersin pozitif olması için düzeltme yapılır.
    if x1 < 0:
        x1 += m0
        
    return x1

p, q = generate_prime(1000, 5000), generate_prime(1000, 5000) # ne kadar büyük alırsanız o kadar uzun sürücek

while p == q: 
    q = generate_prime(1000, 5000) # o kadar sayıdan eşit çıkma olasılıklarına karşın, çok küçük çook

n = p * q  #olay n üzerinden döncek

phi_n = (p-1) * (q-1)  # euler fonksiyonundan geliyor bu formül

e = random.randint(3, phi_n-1)
while math.gcd(e, phi_n) != 1:  # bu 2 sayının EBOB'u 1 olmayana kadar 
    e = random.randint(3, phi_n-1)


d = ters_mod(e, phi_n)  # private key burada oluşturuldu 


print("Public Keyiniz: ", e)
print("Private Keyiniz: ", d)
print("n: ", n)
print("n değerinin Phi: ", phi_n)
print("p: ", p)
print("q: ", q)




message = "Mesajım Bu!"

encoded_message = [ord(ch) for ch in message]

# (m üzeri e) % n = Şifreli mesaj

sifrelenmis_message = [pow(ch, e, n) for ch in encoded_message]

print("Şifrelenmiş Mesaj: ", sifrelenmis_message)

encoded_message = [pow(ch, d, n) for ch in sifrelenmis_message]
message = "".join(chr(ch) for ch in encoded_message)

print(message)