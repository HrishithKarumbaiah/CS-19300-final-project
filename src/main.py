"""CS 19300 Final Project - Main entry point."""


def main():
    """Run the main application loop."""
    print("Welcome to my CS 19300 Final Project!")

    while True:
        print("\n1. Test option")
        print("2. Quit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            print("It works! Ready to add real features.")
        elif choice == "2":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please enter 1 or 2.")


if __name__ == "__main__":
    main()
