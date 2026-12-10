# Dynamic array manually for Multiple Menuitems


class MenuArray:

    def __init__(self, capacity=5):

        self.capacity = capacity
        self.size = 0

        self.array = [None] * self.capacity


    def resize(self):

        new_capacity = self.capacity * 2

        new_array = [None] * new_capacity

        for i in range(self.size):

            new_array[i] = self.array[i]

        self.array = new_array

        self.capacity = new_capacity


    def append(self, item):

        if self.size == self.capacity:

            self.resize()

        self.array[self.size] = item

        self.size += 1


    def get(self, index):

        if index < 0 or index >= self.size:

            return None

        return self.array[index]


    def insert(self, index, item):

        if index < 0 or index > self.size:

            return False

        if self.size == self.capacity:

            self.resize()

        for i in range(self.size, index, -1):

            self.array[i] = self.array[i - 1]

        self.array[index] = item

        self.size += 1

        return True


    def delete(self, index):

        if index < 0 or index >= self.size:

            return False

        for i in range(index, self.size - 1):

            self.array[i] = self.array[i + 1]

        self.array[self.size - 1] = None

        self.size -= 1

        return True


    def update(self, index, item):

        if index < 0 or index >= self.size:

            return False

        self.array[index] = item

        return True


    def display(self):

        for i in range(self.size):

            self.array[i].display()
