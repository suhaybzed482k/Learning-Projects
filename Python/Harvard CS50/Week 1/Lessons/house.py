# match (Python: match/case/_  (use pipe (|) instead of 'or')==> Java: switch/case/default (requires break after each case))
name = input("What's your name? ")

match name:
    case "Harry" | "Hermoine" | "Ron":
        print("Gryffindor")
    case "Draco":
        print("Slytherin")
    case _:
        print("Who?")