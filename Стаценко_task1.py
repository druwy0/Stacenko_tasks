import math
import random
from functools import reduce


def make_prng(seed):
    # state - 16-битное число, ноль брать нельзя (из нуля всегда получается ноль)
    state = seed & 0xFFFF
    if state == 0:
        state = 1

    def gen():
        nonlocal state
        state ^= (state << 7) & 0xFFFF
        state ^= state >> 9
        state ^= (state << 8) & 0xFFFF
        return state % 10

    # нужно, чтобы искать период по внутреннему состоянию
    gen.get_state = lambda: state
    return gen


def evaluate(prng_func, n=10000):
    numbers = list(map(lambda i: prng_func(), range(n)))

    def add_digit(counts, digit):
        counts[digit] += 1
        return counts

    counts = reduce(add_digit, numbers, [0] * 10)
    percents = list(map(lambda c: c * 100 / n, counts))
    squares = reduce(lambda acc, c: acc + (n / 10 - c) ** 2, counts, 0)
    sko = math.sqrt(squares / 10)

    for digit in range(10):
        print(f"{digit}: {percents[digit]:.2f}%")
    print(f"СКО: {sko:.2f}")
    return percents, sko


def find_period(gen):
    seen = {}  # состояние -> номер шага
    step = 0
    while gen.get_state() not in seen:
        seen[gen.get_state()] = step
        gen()
        step += 1
    return step - seen[gen.get_state()]


SEED = 2026
N = 10000

print("Свой PRNG (xorshift16)")
evaluate(make_prng(SEED), N)

print("\nrandom.randint")
random.seed(SEED)  # чтобы результат повторялся при каждом запуске
evaluate(lambda: random.randint(0, 9), N)

print("\nДлина периода:", find_period(make_prng(SEED)))
