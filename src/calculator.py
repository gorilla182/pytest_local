class Calculator:
    def sum(self, a, b):
        return a+b

    def subtract(self,a, b):
        return a-b

    def divide(self, a, b):
        if b == 0:
            print("Нельзя делить на ноль")
        return a/b

    def multiply(self, a, b):
        return a+b

    def quad(self, a):
        return a*a

