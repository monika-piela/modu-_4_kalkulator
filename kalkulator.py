import logging

logging.basicConfig(level=logging.INFO)

# wybór działania
operation = input("Podaj działanie: 1 Dodawanie, 2 Odejmowanie, 3 Mnożenie, 4 Dzielenie: ")

# pobranie liczb
a = float(input("Podaj składnik 1: "))
b = float(input("Podaj składnik 2: "))

# logika
if operation == "1":
    logging.info(f"Dodaję {a:.2f} i {b:.2f}")
    result = a + b

elif operation == "2":
    logging.info(f"Odejmuję {a:.2f} i {b:.2f}")
    result = a - b

elif operation == "3":
    logging.info(f"Mnożę {a:.2f} i {b:.2f}")
    result = a * b

elif operation == "4":
    logging.info(f"Dzielę {a:.2f} i {b:.2f}")
    result = a / b

else:
    print("Niepoprawny wybór!")
    result = None

# wynik
if result is not None:
    print(f"Wynik to {result:.2f}")