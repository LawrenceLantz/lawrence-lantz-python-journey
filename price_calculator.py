# Captain Lawrence's Return to Coding - December 15, 2025

print("=== WELCOME BACK TO THE HELM, CAPTAIN LAWRENCE ===\n")

name = input("Enter your name (or press Enter for 'Captain Lawrence'): ").strip()

if name == "":
    name = "Captain Lawrence"

print(f"\nHello, {name}! ⚓")
print("It's been about 28 years since your last programming voyage,")
print("and today you're taking command again.\n")

number = input("Enter a number you're watching today (stock price, wave height, anything): ").strip()

print(f"\nYou entered: {number}")

if number.replace('.', '', 1).isdigit():  # allows exactly one decimal point
    num = float(number)  # float keeps decimals (56.71 stays 56.71)
    print(f"Double it: {num * 2:.2f}")           # .2f = 2 decimal places
    print(f"Squared: {num ** 2:.2f}")
    print(f"Plus your sea bonus (+27): {num + 27:.2f}")
else:
    print("Not a valid number — but that's okay! We'll get better at catching these.")

print("\nYou just wrote and ran real Python code.")
print("This is the beginning of instinctual fluency.")
print("Outlier's high-paying coding tasks are now in your sights.\n")
print("Python is forgiving and powerful — just like a good ship.")


print("Fair winds and following seas, Captain. 🚀🐍")
