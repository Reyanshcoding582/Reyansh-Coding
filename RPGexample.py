import random

player_hp = 100
player_attack = 15
gold = 0
level = 1
inc = 0

print("=== TEXT RPG ===")

while player_hp > 0 and inc <1:
    print("\n---------------------")
    print(f"Level: {level}")
    print(f"HP: {player_hp}")
    print(f"Gold: {gold}")
    print("---------------------")
    inc = inc + 1
    choice = input("\n1. Explore\n2. Heal (10 Gold)\n3. Quit\nChoose: ")

    if choice == "1":
        enemy_hp = random.randint(30, 60)
        enemy_attack = random.randint(5, 12)

        print("\nA wild monster appears!")

        while enemy_hp > 0 and player_hp > 0:
            print(f"\nYour HP: {player_hp}")
            print(f"Enemy HP: {enemy_hp}")

            action = input("Attack (A) or Run (R): ").lower()

            if action == "a":
                damage = random.randint(8, player_attack)
                enemy_hp -= damage
                print(f"You hit the monster for {damage} damage!")

                if enemy_hp <= 0:
                    reward = random.randint(10, 25)
                    gold += reward
                    level += 1
                    print(f"You defeated the monster! +{reward} Gold")
                    break

                damage = random.randint(3, enemy_attack)
                player_hp -= damage
                print(f"The monster hits you for {damage} damage!")

            elif action == "r":
                print("You escaped!")
                break

    elif choice == "2":
        if gold >= 10:
            gold -= 10
            player_hp += 20
            if player_hp > 100:
                player_hp = 100
            print("You healed 20 HP.")
        else:
            print("Not enough gold!")

    elif choice == "3":
        print("Goodbye!")
        break

if player_hp <= 0:
    print("\nGAME OVER")