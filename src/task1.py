def isEven(value):
    return (value & 1) == 0

# Пример использования
if __name__ == "__main__":
    list = [1, -2, 3, 4]
    for num in list:
        print(f"{num} is even: {isEven(num)}")