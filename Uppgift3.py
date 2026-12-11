ryggsäck = ["ficklampa", "vattenflaska", "karta", "kompass"]

try:
    val = int(input("Vilket föremål vill du ta fram (0-3)? "))
    print(f"Du tog fram: {ryggsäck[val]}")
except ValueError:
    print("Du måste skriva in en giltig siffra.")
except IndexError:
    print("Det finns ingen föremål på den indexen.")