import random
import time
def zakrec():
    symbole = ['💀','⚽','🐦','🦧','🐡']

    wynik = []
    for x in range(3):
        wynik.append(random.choice(symbole))

    return wynik
def wypisz_rzad(rzad):
    print("-----------")
    print("|"+"|".join(rzad)+"|")
    print("-----------")

def wygrana(rzad, zaklad):
    if rzad[0] == rzad[1] == rzad[2]:
        if rzad[0] == '💀':
            return zaklad * 2
        elif rzad[0] == '⚽':
            return zaklad * 3
        elif rzad[0] == '🐦':
            return zaklad * 4
        elif rzad[0] == '🦧':
            return zaklad * 8
        elif rzad[0] == '🐡':
            return zaklad * 15
    return 0

def main():
   balans = int(input("Z jaką sumą pieniężną tu przychodzisz?: "))

   print("----------------------------")
   print("Witaj w Jednorękim Bandycie")
   print("Symbole: 💀 ⚽ 🐦 🦧 🐡")
   print("----------------------------")

   while balans > 0:
       print(f"Balans: {balans}zł")
       print("")
       zaklad = input("Proszę wprowadzić swój zakład: ")
       if not zaklad.isdigit():
           print("Nieprawidłowy zakład.")
           continue
       zaklad = int(zaklad)
       if zaklad > balans:
           print("niewystarczające środki.")
           continue

       if zaklad <= 0:
           print("Zakład musi być większy od zera.")
           continue

       balans -= zaklad

       rzad = zakrec()
       print("Kręce...")
       time.sleep(2)
       wypisz_rzad(rzad)

       wyplata = wygrana(rzad, zaklad)

       if wyplata > 0:
           print(f"Wygrałeś: {wyplata}zł!!!")
       else:
           print("Następnym razem sie uda!")
           print("--------------------------")

       if balans == 0:
           print("--------------------------")
           print("Do zobaczenia!")
       balans += wyplata

if __name__ == '__main__':
    main()