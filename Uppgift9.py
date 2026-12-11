def räkna(tal1, tal2, operator):
    if operator == "+":
        return tal1 + tal2
    elif operator == "-":
        return tal1 - tal2
    elif operator == "*":
        return tal1 * tal2
    elif operator == "/":
        return tal1 / tal2
    else:
        raise ValueError("Ogiltigt räknesätt.")

while True:
    try:
        tal1 = input("Skriv in första talet (eller skriv 'avsluta'): ")

        if tal1.lower() == "avsluta":
            break

        tal1 = float(tal1)
        tal2 = float(input("Skriv in andra talet: "))

        operator = input("Ange räknesätt (+, -, *, /): ")

        resultat = räkna(tal1, tal2, operator)

        print("Resultat:", resultat)
    except ValueError as e:
        print("Fel:", e)
    except ZeroDivisionError:
        print("Du får inte dela med noll.")