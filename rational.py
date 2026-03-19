import math


class Rational:
    def __init__(self, n, d):
        g = math.gcd(n, d)
        self.n = n // g
        self.d = d // g

    def __str__(self):
        return f"{self.n}/{self.d}"

    def get_n(self):
        return self.n

    def get_d(self):
        return self.d

    def __add__(self, other):
        return Rational(self.n * other.d + other.n * self.d, self.d * other.d)

    def __sub__(self, other):
        return Rational(self.n * other.d - other.n * self.d, self.d * other.d)

    def __mul__(self, other):
        return Rational(self.n * other.n, self.d * other.d)

    def __eq__(self, other):
        return self.n * other.d == other.n * self.d

    def __lt__(self, other):
        return self.n * other.d < other.n * self.d

    def __gt__(self, other):
        return self.n * other.d > other.n * self.d
