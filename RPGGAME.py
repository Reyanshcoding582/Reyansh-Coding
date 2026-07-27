import random

player_hp = 100
player_attack = 15
gold = 0
lvl = 0

print("== WILD HUNT (RPG GAME) ==")

while player_hp > 0:
    print("\n--------------")
    print(f"Level: {lvl}")
    print(f"HP: {player_hp}")
    print(f"Gold: {gold}")
    print("--------------")

    choice = input("1. Explore  2. Heal  3. Quit   Choose: ")

    if choice == "1":
        enemy_hp = random.randint(30, 60)
        enemy_attack = random.randint(3, 20)

        print("\nA Jungle Monster has APPEARED!")

        while enemy_hp > 0 and player_hp > 0:
            print("----------------")
            print(f"Your HP: {player_hp}")
            print(f"Enemy HP: {enemy_hp}")
            print("----------------")

            action = input("Press A to attack, or R to run! ").lower()

            if action == "a":
                damage = random.randint(5, player_attack)
                enemy_hp -= damage
                print(f"You hit the monster for {damage} damage!")

                if enemy_hp <= 0:
                    reward = random.randint(10, 30)
                    gold += reward
                    lvl += 1
                    print(f"You defeated the monster!")
                    print(f"You found {reward} gold!")
                    break

                enemy_damage = random.randint(1, enemy_attack)
                player_hp -= enemy_damage
                print(f"Monster hit you for {enemy_damage} damage!")

            elif action == "r":
                print("You successfully ran away!")
                break

            else:
                print("Invalid choice.")

    elif choice == "2":
        heal = random.randint(4, 23)
        player_hp = min(player_hp + heal, 100)
        print(f"You healed {heal} HP! HP is now {player_hp}.")

    elif choice == "3":
        print("Goodbye!")
        break

    else:
        print("Invalid choice.")

if player_hp <= 0:
    print("\nYou have been defeated!")
    print(f"Final Level: {lvl}")
    print(f"Gold Collected: {gold}")
    print("If you have feedback, please say in words of person to person.")