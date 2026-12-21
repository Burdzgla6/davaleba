# Task 1 

import requests
import time
from concurrent.futures import ThreadPoolExecutor


def fetch_post(post_id):
    url = f'https://jsonplaceholder.typicode.com/posts/{post_id}'

    response = requests.get(url, timeout=10)
    response.raise_for_status()

    data = response.json()

    return data['title']


start = time.perf_counter()

sequential_results = []

for post_id in range(1, 51):
    sequential_results.append(fetch_post(post_id))

end = time.perf_counter()

sequential_time = end - start


print('Sequential:', sequential_time)


for workers in [1, 5, 10, 25]:
    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=workers) as executor:
        results = list(executor.map(fetch_post, range(1, 51)))

    end = time.perf_counter()

    parallel_time = end - start

    print(f'ThreadPool, workers={workers}: {parallel_time:.2f} seconds')

    if results != sequential_results:
        print('Results do not match!')
        break

    print('Results match!')


# Task 2


import threading
import time


class BankAccount:
    def __init__(self, balance=0, use_lock=False):
        self.balance = balance
        self._lock = threading.Lock() if use_lock else None

    def deposit(self, amount):
        if self._lock:
            with self._lock:
                current = self.balance
                time.sleep(0.0001)
                self.balance = current + amount
        else:
            current = self.balance
            time.sleep(0.0001)
            self.balance = current + amount

    def withdraw(self, amount):
        if self._lock:
            with self._lock:
                current = self.balance
                time.sleep(0.0001)

                if current < amount:
                    raise ValueError('Not enough money')

                self.balance = current - amount
        else:
            current = self.balance
            time.sleep(0.0001)

            if current < amount:
                raise ValueError('Not enough money')

            self.balance = current - amount


def make_deposits(account):
    for _ in range(100):
        account.deposit(10)


def make_withdrawals(account):
    for _ in range(100):
        account.withdraw(10)


def run_threads(function, account, count=10):
    threads = []

    for _ in range(count):
        thread = threading.Thread(target=function, args=(account,))
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()


if __name__ == '__main__':

    account1 = BankAccount(0)

    run_threads(make_deposits, account1)

    print('Without Lock:', account1.balance)
    print('Expected: 10000')

    account2 = BankAccount(0, use_lock=True)

    run_threads(make_deposits, account2)

    print('With Lock:', account2.balance)
    print('Expected: 10000')

    account3 = BankAccount(5000, use_lock=True)

    threads = []

    for _ in range(5):
        t1 = threading.Thread(target=make_deposits, args=(account3,))
        t2 = threading.Thread(target=make_withdrawals, args=(account3,))

        threads.append(t1)
        threads.append(t2)

        t1.start()
        t2.start()

    for thread in threads:
        thread.join()

    print('Deposit + Withdrawal:', account3.balance)
    print('Expected: 5000')


# Task 3


import time
from concurrent.futures import ThreadPoolExecutor, ProcessPoolExecutor


def is_prime(n):
    if n < 2:
        return False

    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False

    return True


def count_primes(start, end):
    return sum(1 for n in range(start, end) if is_prime(n))


if __name__ == '__main__':

    ranges = [
        (0, 500_000),
        (500_000, 1_000_000),
        (1_000_000, 1_500_000),
        (1_500_000, 2_000_000)
    ]

    starts = [r[0] for r in ranges]
    ends = [r[1] for r in ranges]

    start = time.perf_counter()

    sequential_results = []

    for first, last in ranges:
        sequential_results.append(count_primes(first, last))

    sequential_total = sum(sequential_results)

    end = time.perf_counter()

    sequential_time = end - start

    print(f'Sequential: {sequential_time:.2f} seconds')
    print('Total primes:', sequential_total)

    start = time.perf_counter()

    with ThreadPoolExecutor(max_workers=4) as executor:
        thread_results = list(executor.map(count_primes, starts, ends))

    thread_total = sum(thread_results)

    end = time.perf_counter()

    thread_time = end - start

    print(f'Threads: {thread_time:.2f} seconds')
    print('Total primes:', thread_total)

    start = time.perf_counter()

    with ProcessPoolExecutor(max_workers=4) as executor:
        process_results = list(executor.map(count_primes, starts, ends))

    process_total = sum(process_results)

    end = time.perf_counter()

    process_time = end - start

    print(f'Processes: {process_time:.2f} seconds')
    print('Total primes:', process_total)

    print('\nComparison:')
    print(f'{"Variant":<20} {"Time (sec)":<15} {"Prime numbers"}')
    print(f'{"Sequential":<20} {sequential_time:<15.2f} {sequential_total}')
    print(f'{"Threads (4)":<20} {thread_time:<15.2f} {thread_total}')
    print(f'{"Processes (4)":<20} {process_time:<15.2f} {process_total}')

    assert sequential_total == 148933
    assert thread_total == 148933
    assert process_total == 148933

    print('\nAll results are correct!')
