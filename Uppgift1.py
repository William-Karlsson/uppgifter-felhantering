try:
    ålder = int(input("Hur gammal är du? "))
    födelsear = 2026 - ålder
    print(f"Du föddes år {födelsear}!!")
except ValueError:
    print("Vänligen skriv en giltig ålder med siffror.")