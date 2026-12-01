from calculable import Calulable, Addition, Multiplication

class Wrong:
    def calc(self):
        return 10.0

class Calculator:
    def execute(self, operation: Calulable, **kwargs):
        return operation.calculate(**kwargs)


if __name__ == "__main__":
    calc = Calculator()
    addition = Addition()
    result = calc.execute(addition, a = 10, b = 20)
    print(result)
    mul = Multiplication()
    result = calc.execute(mul, a = 10, b= 20)
    print(result)

    wrong = Wrong()
    result = calc.execute(wrong, a = 10, b= 20)
    print(result)