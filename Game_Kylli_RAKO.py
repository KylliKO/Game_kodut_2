from random import randint

pc_nr = randint(1, 100)
steps = 0
game_over = False
cheated = False
#print(pc_nr) # testimiseks võid selle lahti teha

def ask():
    global steps, game_over, cheated, pc_nr
    try:
        user_nr = int(input('Sisesta number (1-100): '))
    except ValueError:
        print("Palun sisesta täisarv.")
        return

    steps += 1

    if user_nr == 1000:
        # pc_nr on nüüd nähtav, sest deklaratsioon on global
        print(f'Leidsid mu nõrga koha, õige vastus on {pc_nr}. ')
        cheated = True
        game_over = True
    elif user_nr > pc_nr:
        print('väiksem')
    elif user_nr < pc_nr:
        print('suurem')
    else:
        print(f'Arvasid numbri ära {steps} sammuga.')
        game_over = True

def lets_play():
    global pc_nr, steps, game_over, cheated

    while True:
        # lähtesta iga vooru alguses
        pc_nr = randint(1, 100)
        steps = 0
        game_over = False
        cheated = False

        # mänguvoor
        while not game_over:
            ask()

        # Kui ei petetud, salvesta tulemus faili
        if not cheated:
            name = input("Sisesta oma nimi: ").strip()
            if name:
                try:
                    with open("results.txt", "a", encoding="utf-8") as f:
                        f.write(f"{name};{steps}\n")
                    print("Tulemus salvestatud.")
                except Exception as e:
                    print(f"Viga faili kirjutamisel: {e}")
            else:
                print("Nime ei sisestatud — tulemust ei salvestatud.")
        else:
            print("Petmine tuvastatud — tulemust ei salvestata.")

        # Kuvame results.txt sisu
        try:
            with open("results.txt", "r", encoding="utf-8") as f:
                content = f.read().strip()
                if content:
                    print("\nTulemused:")
                    print(content)
                else:
                    print("\nTulemuste fail on tühi.")
        except FileNotFoundError:
            print("\nTulemuste faili pole veel loodud.")

        # Kas mängida uuesti?
        while True:
            again = input("Kas mängida uuesti? Jah (J) / Ei (E): ").strip().upper()
            if again == "J":
                break  # alustame uue vooruga
            elif again == "E":
                print("Mäng läbi. Aitäh mängimast!")
                return
            else:
                print("Palun vasta J (jah) või E (ei).")

if __name__ == "__main__":
    lets_play()
