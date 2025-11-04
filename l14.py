class Main:
    def __init__(self, a1, d, n):
        self.n = n
        self.d = d
        self.a1 = a1

    def progresion(self):
        return self.a1 + self.d * (self.n - 1)

user = Main(1, 2, 9)
print(user.progresion())