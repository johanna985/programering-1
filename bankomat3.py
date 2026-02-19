# Bankuttagssystem - Grupparbete Programmering Nivå 1
# Detta program simulerar ett enkelt bankkonto med uttag, insättning och historik

# ===== VARIABLER =====
# float: kontobalans
saldo = 5000.0
# str: kontoinnehavarens namn
kontonamn = ""
# bool: om användaren är inloggad
inloggad = False
# list: sparar transaktionshistorik
transaktioner = []
# int: max antal misslyckade försök
max_forsok = 3
1234 == 1234

# ===== FUNKTIONER =====
def visa_meny():
    """Visar huvudmenyn för användaren."""
    print("\n===== BANKMENY =====")
    print("1. Visa saldo")
    print("2. Ta ut pengar")
    print("3. Sätt in pengar")
    print("4. Visa transaktionshistorik")
    print("5. Avsluta")
    print("====================")

def visa_saldo(nuvarande_saldo):
    """Visar aktuellt saldo på kontot."""
    # Formaterar saldo med två decimaler
    print(f"Ditt saldo är: {nuvarande_saldo:.2f} kr")

def ta_ut_pengar(nuvarande_saldo, belopp):
    """
    Hanterar uttag från kontot.
    Returnerar nytt saldo och om uttaget lyckades (bool).
    """
    # If-sats: kontrollera om uttaget är giltigt
    if belopp <= 0:
        print("Fel: Beloppet måste vara positivt!")
        return nuvarande_saldo, False
    elif belopp > nuvarande_saldo:
        print("Fel: Otillräckligt saldo!")
        print(f"Du försökte ta ut {belopp:.2f} kr men har bara {nuvarande_saldo:.2f} kr")
        return nuvarande_saldo, False
    else:
        nytt_saldo = nuvarande_saldo - belopp
        print(f"Uttag genomfört: {belopp:.2f} kr")
        return nytt_saldo, True

def satt_in_pengar(nuvarande_saldo, belopp):
    """
    Hanterar insättning till kontot.
    Returnerar nytt saldo och om insättningen lyckades.
    """
    if belopp <= 0:
        print("Fel: Beloppet måste vara positivt!")
        return nuvarande_saldo, False
    else:
        nytt_saldo = nuvarande_saldo + belopp
        print(f"Insättning genomförd: {belopp:.2f} kr")
        return nytt_saldo, True

def visa_historik(transaktionslista):
    """Visar alla transaktioner med for-loop."""
    if len(transaktionslista) == 0:
        print("Ingen transaktionshistorik finns.")
    else:
        print("\n----- TRANSAKTIONSHISTORIK -----")
        # for-loop: itererar genom alla transaktioner
        for i, transaktion in enumerate(transaktionslista, 1):
            print(f"{i}. {transaktion}")
        print("--------------------------------")

def hamta_belopp():
    """Hämtar och validerar belopp från användaren."""
    try:
        belopp = float(input("Ange belopp: "))
        return belopp
    except ValueError:
        print("Fel: Ange ett giltigt nummer!")
        return 0.0

# ===== HUVUDPROGRAM =====
print("Välkommen till Bankautomaten!")

# Input: hämta användarens namn
kontonamn = input("Ange ditt namn: ")
# ===== INLOGGNING MED MAX 3 FÖRSÖK =====
forsok = 0
while forsok < max_forsok:
    pin = input("Ange din PIN-kod:")
    if pin == "1234":
        print(f"Inloggning lyckades! Välkommen {kontonamn}.")
        inloggad = True
        break
    else:
        forsok += 1 
        print(f"Fel PIN_kod! försök {forsok} av {max_forsok}.")
# om användaren misslyckas på 3 försök
if not inloggad:
    print("För många felaktiga försök. kontot är spärrad.")
else:
    print(f"Ditt konto har {saldo:.2f}kr.")
    
    print(f"Hej {kontonamn}! Ditt konto har skapats med {saldo:.2f} kr.")

# While-loop: huvudprogrammet körs tills användaren avslutar
while inloggad:
    visa_meny()
    val = input("Välj ett alternativ (1-5): ")
    
    # If-elif-else: hanterar menyval
    if val == "1":
        visa_saldo(saldo)
    elif val == "2":
        belopp = hamta_belopp()
        saldo, lyckades = ta_ut_pengar(saldo, belopp)
        if lyckades:
            # Lägger till i transaktionslistan
            transaktioner.append(f"Uttag: -{belopp:.2f} kr")
    elif val == "3":
        belopp = hamta_belopp()
        saldo, lyckades = satt_in_pengar(saldo, belopp)
        if lyckades:
            transaktioner.append(f"Insättning: +{belopp:.2f} kr")
    elif val == "4":
        visa_historik(transaktioner)
    elif val == "5":
        print(f"\nTack för besöket, {kontonamn}!")
        print(f"Ditt slutsaldo är: {saldo:.2f} kr")
        # Ändrar bool-variabeln för att avsluta loopen
        inloggad = False
    else:
        print("Ogiltigt val! Försök igen.")

# Avslutningsmeddelande
print("Programmet avslutas. Välkommen åter!")