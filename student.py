class Student:
    def __init__(self, name, n):
        self.name = name
        self.test_scores = [0] * n

    def getName(self):
        return self.name

    def getScore(self, position):
        return self.test_scores[position - 1]

    def setScore(self, position, value):
        self.test_scores[position - 1] = value

    def getHighestScore(self):
        return max(self.test_scores)

    def getAverageScore(self):
        return sum(self.test_scores) / len(self.test_scores)

    def __str__(self):
        return f"Name: {self.name}, Scores: {self.test_scores}"
