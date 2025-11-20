# Tebak angka menggunakan
# 1. While True
# 2. Conditional
# 3. Break & Continue

import os, time, random

while True:
    print("Tebak Angka!")
    print("-- Rules --")
    print("Kekurangan! Ketika angka terlalu sedikit dari target.")
    print("Kelebihan! Ketika angka terlalu banyak dari target.")
    print("Anda mempunyai 5 nyawa.")
    print("-- Rules --")
    print("1. Main")
    print("2. Keluar")
    coiss = int(input("= "))
    if coiss == 1:
        print("Lets play!")
        tebak = random.randint(1,10)
        nyawa = 5
        while True:
            if nyawa <= 0:
                print("GAME OVER! Nyawa anda habis.")
                print("Angka rahasianya adalah = ", tebak)
                break
            
            print("Nyawa tersisa = ", nyawa)
            masuk = int(input("Tebak angkanya! = "))
            if masuk == tebak:
                print("Yeee ketebak!")
                print("Angkanya adalah =", tebak)
                print("Selamat! Kamu dapat... yah ga dapet apa apa.")
                break
            elif masuk > tebak:
                print("Yahh.. kelebihan!")
                nyawa = nyawa - 1
            elif masuk < tebak:
                print("Yahh.. kekurangan!")
                nyawa = nyawa - 1
    elif coiss == 2:
        print("Papay ❤ !")
        break 
    else:
        print("Salah input!")