while True:
    try:
        tal = int(input("Skriv ett heltal: "))
        break
    except ValueError:
        print("Vänligen försök igen med ett giltigt heltal.")

print("Du skrev:", tal)