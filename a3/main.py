class Repeat:
    def __init__(self):
        self.numbers = {}

    def add(self, x, k):
        if x in self.numbers:
            self.numbers[x] += k
        else:
            self.numbers[x] = k

    def check(self):
        for count in self.numbers.values():
            if count >= 3:
                return False
        return True


if __name__ == "__main__":
    t = Repeat()
    print(t.check())  # True
    t.add(1, 3)
    print(t.check())  # True
    t.add(2, 3)
    print(t.check())  # False
    t.add(2, 2)
    print(t.check())  # True
    t.add(3, 1)
    print(t.check())  # True
    t.add(3, 4)
    print(t.check())  # False
