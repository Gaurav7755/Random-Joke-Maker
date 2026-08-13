
import requests

# API URL
url = "https://official-joke-api.appspot.com/random_joke"

print("Welcome to Random Joke App")

# Repeat until user exits
while True:

    # Send GET request
    response = requests.get(url)

    # Check request
    if response.status_code == 200:

        # Convert JSON to dictionary
        joke = response.json()

        print("\nHere's Your Joke")

        # Show setup
        print("Setup:")
        print(joke["setup"])

        input("\nPress Enter to see the punchline...")

        # Show punchline
        print("\nPunchline:")
        print(joke["punchline"])

    else:
        print("\nCould not fetch the joke.")
        print("Status Code:", response.status_code)

    print("\n" + "-" * 40)

    # Ask user
    choice = input("Do you want another joke? (yes/no): ").lower()

    # Exit program
    if choice == "no":
        print("\nThank you for using Random Joke App.")
        print("Goodbye!")
        break

    # Show next joke
    elif choice == "yes":
        continue

    # Invalid input
    else:
        print("\nInvalid choice.")
        print("Program Closed.")
        break