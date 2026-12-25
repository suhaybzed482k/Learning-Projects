def main():
    # Ask user for their name, remove whitespace from string (.strip(), .lstrip(), .rstrip()) and capitalize user's name (.capitalize(), .title(), etc.)
    name = input("What's your name? ").strip().title()

    # Split user's name into first name and last name (.split()) --> first, last = name.split(" ")

    # Say hello to user (notes: positional parameters vs. named parameters, f strings)
    print(f"hello, {name}")

    hello()
    name1 = input("What's your name? ")
    hello(name1)

# Function definitions
def hello(to="world"):
  print("hello,", to)

main()