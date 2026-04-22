class CoroutineGenerator:
    def __init__(self, max_value):
        self.max_value = max_value
        self.current_value = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.current_value < self.max_value:
            value = self.current_value
            self.current_value += 1
            return value
        else:
            raise StopIteration

def coroutine_generator(max_value):
    while True:
        received = yield
        if received is not None:
            print(f"Received: {received}")
        if received == max_value:
            break

def main():
    max_value = 10
    generator = CoroutineGenerator(max_value)
    coroutine = coroutine_generator(max_value)

    next(coroutine)
    for i in generator:
        print(f"Sent: {i}")
        coroutine.send(i)

    print("Coroutine finished")

if __name__ == "__main__":
    main()

def fibonacci(n):
    a, b = 0, 1
    for _ in range(n):
        yield a
        a, b = b, a + b

def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

def prime_generator(n):
    count = 0
    num = 2
    while count < n:
        if is_prime(num):
            yield num
            count += 1
        num += 1

def main2():
    n = 10
    for prime in prime_generator(n):
        print(prime)

if __name__ == "__main__":
    main2()

class InfiniteSequence:
    def __init__(self):
        self.current = 0

    def __iter__(self):
        return self

    def __next__(self):
        value = self.current
        self.current += 1
        return value

def main3():
    sequence = InfiniteSequence()
    for _ in range(10):
        print(next(sequence))

if __name__ == "__main__":
    main3()