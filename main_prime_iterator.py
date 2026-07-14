from collections.abc import Iterable

class PrimeIterator(Iterable):
    def __init__(self, start: int=2, end: int | None=None) -> None:
        self.current = start
        self.end = end

    @classmethod
    def is_prime(cls, num: int) -> bool:
        if num < 2:
            return False

        for val in range(2, int(num**0.5)+1):
            if num % val == 0:
                return False

        return True

    def __next__(self) -> int:
        while self.current != self.end:
            if self.is_prime(self.current):
                prime_number = self.current
                self.current += 1
                return prime_number

            self.current += 1
        raise StopIteration()

def main() -> None:
    for idx, prime in zip(range(1,17), PrimeIterator()):
        print(idx, prime)

    print()

    for idx, prime in enumerate( PrimeIterator(end=100), start=1):
        print(idx, prime)

    print()

    for idx, prime in PrimeIterator(start=20, end=100):
        print(idx, prime)

if __name__ == '__main__':
    main()