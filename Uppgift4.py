def dela_nota(totalt, antal_personer):
    return totalt / antal_personer

try:
    totalt = float(input("Hur mycket kostade det? "))
    antal_personer = int(input("Hur många ska dela på notan? "))

    summa = dela_nota(totalt, antal_personer)

    print(f"Varje person ska betala {summa} kr.")
except ValueError:
    print("Vänligen skriv in giltiga siffror")
except ZeroDivisionError:
    print("Det går inte att dela notan på noll personer.")