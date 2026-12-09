history = "history.txt"

def show_history():
    with(open(history, "r", encoding="utf-8")) as file:
        print(file.read())

def ask():
    a = int(input("enter a: "))
    b = int(input("enter b: "))
    result = a + b
    print(result)
    with open(history, "a", encoding="utf-8") as file:
        file.write(f"{a} + {b} = {result}\n")

    print("history ")
    show_history()

if __name__ == "__main__":
    ask()
