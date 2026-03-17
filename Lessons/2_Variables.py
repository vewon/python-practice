# These are Strings. They can include numbers, but they are a string of characters.
first_name = "Leon"
last_name = "Kennedy"

print(f"{first_name} {last_name}")
print(f"Oh Mr. {last_name}, you entertain me. To show my appreciation, I will help you awaken from your world of clichés.")

# These are Integers. They are whole numbers.
major = 10
minor = 21
patch = 11

print(f"新しいバージョンは{major}.{minor}.{patch}です。")

# These are Floats. It contains decimals.
pi = 3.14159

print(f"The value of pi is approximately {pi}")

# Booleans. These are either true or false.
is_sale = False
is_bought = True

if is_sale:
    print("The game is on sale.")
    if is_bought:
        print("You bought the game on a sale! Nice!")
else:
    print("The game is NOT on sale")
    if is_bought:
        print("You bought the game even if there is no sale. :(")