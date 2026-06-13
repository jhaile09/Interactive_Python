
def three_options(text, optionA, optionB, optionC):
    """
    Display three choices and return the player's selection.
    """
    print("\n" + text)
    print(f"A. {optionA}")
    print(f"B. {optionB}")
    print(f"C. {optionC}")

    user_choice = input("Choose A, B, or C: ").upper()

    while user_choice not in ["A", "B", "C"]:
        print("Invalid option, try again.")
        user_choice = input("Choose A, B, or C: ").upper()

    return user_choice


def adventure():
    print("=== THE LOST CRYSTAL OF ELDORIA ===")
    print("You are an adventurer searching for the legendary Crystal of Eldoria.")
    print("The crystal is said to grant unlimited wisdom to whoever finds it.")

    choice1 = three_options(
        "You stand at the edge of a mysterious kingdom. Where do you go?",
        "Enter the Dark Forest",
        "Travel to the Mountain Pass",
        "Visit the Seaside Village"
    )

    # Forest Path
    if choice1 == "A":
        choice2 = three_options(
            "In the forest you discover an injured wizard.",
            "Help the wizard",
            "Ignore him and continue walking",
            "Attempt to steal his bag"
        )

        if choice2 == "A":
            choice3 = three_options(
                "The wizard thanks you and gives you a map leading to ancient ruins.",
                "Follow the map immediately",
                "Ask the wizard for more information",
                "Sell the map in town"
            )

            if choice3 == "A":
                choice4 = three_options(
                    "You arrive at the ruins and find a stone door with three symbols.",
                    "Press the sun symbol",
                    "Press the moon symbol",
                    "Press the dragon symbol"
                )

                if choice4 == "B":
                    print("\nThe door opens! Inside rests the Crystal of Eldoria.")
                    print("You have completed your quest and become a legendary hero.")
                    return True
                else:
                    print("\nA trap activates and the ruins collapse.")
                    return False

            elif choice3 == "B":
                print("\nThe wizard reveals the moon symbol is the correct choice.")
                print("You later find the crystal and become a hero.")
                return True

            else:
                print("\nThe map was fake to everyone except you. You lose your chance forever.")
                return False

        elif choice2 == "B":
            print("\nYou get lost in the forest and wander for days.")
            return False

        else:
            print("\nThe wizard was secretly powerful and turns you into a frog.")
            return False

    # Mountain Path
    elif choice1 == "B":
        choice2 = three_options(
            "A giant bridge blocks your path and a troll demands payment.",
            "Pay the troll",
            "Challenge the troll to a duel",
            "Search for another route"
        )

        if choice2 == "A":
            print("\nThe troll takes your gold and still refuses to let you pass.")
            return False

        elif choice2 == "B":
            choice3 = three_options(
                "You defeat the troll. Beyond the bridge lies a dragon's cave.",
                "Enter the cave",
                "Rest outside the cave",
                "Return home"
            )

            if choice3 == "A":
                print("\nInside the cave, the dragon guards the Crystal of Eldoria.")
                print("Impressed by your bravery, it gifts the crystal to you.")
                return True

            elif choice3 == "B":
                print("\nYou fall asleep and bandits steal your supplies.")
                return False

            else:
                print("\nYou give up on the adventure.")
                return False

        else:
            print("\nYou discover a hidden path but slip and fall into a ravine.")
            return False

    # Village Path
    else:
        choice2 = three_options(
            "The Seaside Village is celebrating a festival.",
            "Join the festival",
            "Talk to an old sailor",
            "Sneak into the mayor's house"
        )

        if choice2 == "A":
            print("\nYou enjoy the festival but forget about your quest.")
            return False

        elif choice2 == "B":
            choice3 = three_options(
                "The sailor tells you of an island where the crystal is hidden.",
                "Sail to the island",
                "Ask him to come with you",
                "Ignore the story"
            )

            if choice3 == "A":
                choice4 = three_options(
                    "You reach the island and find three treasure chests.",
                    "Open the golden chest",
                    "Open the silver chest",
                    "Open the wooden chest"
                )

                if choice4 == "C":
                    print("\nThe wooden chest contains the Crystal of Eldoria!")
                    print("You return home as one of the greatest adventurers ever.")
                    return True
                else:
                    print("\nThe chest was trapped. Your adventure ends here.")
                    return False

            elif choice3 == "B":
                print("\nThe sailor joins you and helps you find the crystal.")
                return True

            else:
                print("\nYou ignore the sailor and never discover the island.")
                return False

        else:
            print("\nThe mayor catches you and throws you in jail.")
            return False


if __name__ == "__main__":
    print()
    ending = adventure()
    print("\nQuest Successful:", ending)
