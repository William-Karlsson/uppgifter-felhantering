def registrera_anvandare(användarnamn, ålder):
    if not användarnamn.strip():
        raise ValueError("Användarnamnet kan inte vara tomt.")

    if not isinstance(ålder, int):
        raise TypeError("Åldern får endast vara ett heltal.")

    if ålder < 13:
        raise ValueError("Användaren måste 13 år eller äldre.")

    print(f"Användaren {användarnamn} har registrerats.")

try:
    registrera_anvandare("William", 16) # fungerar fint
    registrera_anvandare("", 20) # tomt användarnamn
    registrera_anvandare("Någon", 12) # för ung
    registrera_anvandare("Någon annan", "15") # åldern är inte ett heltal
except (ValueError, TypeError) as e:
    print("Fel:", e)