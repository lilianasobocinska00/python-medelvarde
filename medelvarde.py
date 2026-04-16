# Be användaren ange poäng för tre prov
poang1 = float(input("Ange poäng på första provet: "))
poang2 = float(input("Ange poäng på andra provet: "))
poang3 = float(input("Ange poäng på tredje provet: "))

# Beräkna medelvärdet
medelvarde = (poang1 + poang2 + poang3) / 3

# Skriv ut resultatet
print(f"Ditt medelvärde är: {medelvarde:.2f}")

# Kontrollera om medelvärdet är över 90
if medelvarde > 90:
    print("Bra jobbat!")
