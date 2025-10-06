class SimpleCircularBuffer:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Ёмкость должна быть больше 0")
        self.capacity = capacity
        self.buffer = []

    def enqueue(self, item):
        if len(self.buffer) >= self.capacity:
            self.buffer.pop(0)
        self.buffer.append(item)

    def dequeue(self):

        # Извлечение первого элемента. Если буфер пуст, ошибка.

        if not self.buffer:
            raise IndexError("Буфер пуст")
        return self.buffer.pop(0)

    def is_empty(self):
        return len(self.buffer) == 0

    def is_full(self):
        return len(self.buffer) == self.capacity

class EasyCircularBuffer:
    def __init__(self, capacity):
        if capacity <= 0:
            raise ValueError("Ёмкость должна быть больше 0")
        self.capacity = capacity
        self.buffer = [None] * capacity
        self.next_pos = 0
        self.size = 0

    def enqueue(self, item):
        self.buffer[self.next_pos] = item
        self.next_pos = (self.next_pos + 1) % self.capacity
        if self.size < self.capacity:
            self.size += 1

    def dequeue(self):
        if self.size == 0:
            raise IndexError("Буфер пуст")
        index = (self.next_pos - self.size) % self.capacity
        item = self.buffer[index]
        self.buffer[index] = None
        self.size -= 1
        return item

    def is_empty(self):
        return self.size == 0

    def is_full(self):
        return self.size == self.capacity

# Пример использования
if __name__ == "__main__":
    buf = EasyCircularBuffer(3)
    buf.enqueue('A')
    buf.enqueue('B')
    buf.enqueue('C')
    buf.enqueue('D')
    print(buf.dequeue()) 
    print(buf.buffer)  