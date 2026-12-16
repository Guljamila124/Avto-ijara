
# Har bir mashina: ati ham onin 1 kunlik bahasi $
cars = [
    {"car": "Spark", "baha": 20},
    {"car": "Gentra", "baha": 35},
    {"car": "Tracker", "baha": 70},
]


menyu = """
1. Mashinalar
2. Ijaraga aliw
3. Balans
4. Exit
"""


def ijara(balans):
    car = input("Mashina atin kiritin: ")
    selected = None

    for m in cars:
        if m["car"] == car:
            selected = m
            break

    if selected is None:
        print("We have like a car")
        return balans

    try:
        kun = int(input("neshe kunge kerek?: "))
    except ValueError:
        print("Tek san kiritin!")
        return balans

    if kun <= 0:
        print("San 0 den joqari boliwi shart!")
        return balans

    total = selected["baha"] * kun
    print(f"Total: ${total}")

    if balans >= total:
        balans -= total
        print("Mashina ijaraga aldin!")
    else:
        print("Money jeterli emes")

    return balans


def main():
    balans = 250  # Dollarda

    while True:
        print()
        print(menyu)
        select = int(input("Select (1-4): "))

        if select == 1:
            for m in cars:
                print(f"{m['car']} - ${m['baha']} / kun")
        elif select == 2:
            balans = ijara(balans)
        elif select == 3:
            print(f"Balans: ${balans}")
        elif select == 4:
            print("Bye Bye")
            break

main()
