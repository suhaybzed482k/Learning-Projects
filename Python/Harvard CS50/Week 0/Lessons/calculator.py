# (+ - * / %), int(), float(), round(), f string with :, for commas in numbers, f string with :.Nf to round float to N number of decimal places, 
"""
x = float(input("What's x? "))
y = float(input("What's y? "))

z = round(x + y)

zz = x / y

print(f"{z:,}")
print(f"{zz:.2f}")
"""
def main():
  x = int(input("What's x? "))
  print("x squared is", square(x))

# n * n, n ** 2, pow(n, 2)
def square(n):
  return pow(n, 2)

main()
