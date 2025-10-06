def fast_sort(arr):
    return sorted(arr)

if __name__ == "__main__":
    import random
    arr = [random.randint(1, 100) for _ in range(10)]
    print("До сортировки:", arr)
    print("После сортировки:", fast_sort(arr))