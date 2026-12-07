#!/usr/bin/python3
"""Prime Game: Maria and Ben take turns removing a prime and its multiples."""


def isWinner(x, nums):
    """Return the name of the player who won the most rounds.

    x: number of rounds
    nums: list with the value of n for each round
    Returns "Maria", "Ben", or None if the winner cannot be determined.
    """
    if not isinstance(x, int) or x <= 0 or not nums:
        return None

    rounds = min(x, len(nums))
    biggest = max(nums[:rounds])
    if biggest < 2:
        biggest = 2

    # Sieve of Eratosthenes up to the largest n.
    is_prime = [True] * (biggest + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(biggest ** 0.5) + 1):
        if is_prime[i]:
            for multiple in range(i * i, biggest + 1, i):
                is_prime[multiple] = False

    # prime_count[n] = how many primes are <= n.
    prime_count = [0] * (biggest + 1)
    for i in range(2, biggest + 1):
        prime_count[i] = prime_count[i - 1] + (1 if is_prime[i] else 0)

    # Each move removes exactly one prime from play (a prime is never a
    # multiple of a smaller prime), so a round lasts prime_count[n] moves.
    # Maria moves first: she wins when that count is odd.
    maria = ben = 0
    for n in nums[:rounds]:
        if n < 1:
            continue
        if prime_count[n] % 2 == 1:
            maria += 1
        else:
            ben += 1

    if maria > ben:
        return "Maria"
    if ben > maria:
        return "Ben"
    return None
