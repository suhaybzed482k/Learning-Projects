# Module/Remainder (%), Data Types (str, int, float, bool)
def main():
    x = int(input("What's x? "))
    if is_even(x):
        print(f"{x} is even")
    else:
        print(f"{x} is odd")

def is_even(n):
    # return True if n % 2 == 0 else False (Ternary, accepts any "truthy/falsy")
    return n % 2 == 0

main()