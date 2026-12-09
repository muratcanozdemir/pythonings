class Basket:
    created = 0

    def __init__(self):
        self.items = []
        type(self).created += 1

    def add(self, item):
        self.items.append(item)
