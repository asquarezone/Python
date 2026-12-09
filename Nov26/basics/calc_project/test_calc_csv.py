import csv

history = "history.csv"

def show_history():
    with open(history, "r", encoding="utf-8", newline="") as file:
        reader = csv.reader(file)
        for row in reader:
            print(row)

def ask():
    a = int(input("enter a: "))
    b = int(input("enter b: "))
    result = a + b
    print(result)

    with open(history, "a", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([a, b, result])
        
    show_history()

if __name__ == "__main__":
    ask()
