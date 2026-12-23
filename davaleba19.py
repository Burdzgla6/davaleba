# Task 1 

import asyncio
import time


async def download(name, seconds):
    print(f'{name} START')
    await asyncio.sleep(seconds)
    print(f'{name} DONE')
    return f'{name} done'


async def run_await():
    print('\n--- await, one by one ---')
    start = time.perf_counter()

    result_a = await download('file_a', 3)
    result_b = await download('file_b', 1)
    result_c = await download('file_c', 2)

    results = [result_a, result_b, result_c]

    print(f'Results: {results}')
    print(f'Total time: {time.perf_counter() - start:.2f} seconds')


async def run_tasks():
    print('\n--- create_task ---')
    start = time.perf_counter()

    task_a = asyncio.create_task(download('file_a', 3))
    task_b = asyncio.create_task(download('file_b', 1))
    task_c = asyncio.create_task(download('file_c', 2))

    result_a = await task_a
    result_b = await task_b
    result_c = await task_c

    results = [result_a, result_b, result_c]

    print(f'Results: {results}')
    print(f'Total time: {time.perf_counter() - start:.2f} seconds')


async def run_gather():
    print('\n--- gather ---')
    start = time.perf_counter()

    results = await asyncio.gather(
        download('file_a', 3),
        download('file_b', 1),
        download('file_c', 2)
    )

    print(f'Results: {results}')
    print(f'Total time: {time.perf_counter() - start:.2f} seconds')


async def main():
    await run_await()
    await run_tasks()
    await run_gather()


if __name__ == '__main__':
    asyncio.run(main())



# Task 2


async def parse_age(value):
    await asyncio.sleep(0.5)

    if not value.isdigit():
        raise ValueError(f"'{value}' is not a number")

    return int(value)


async def main():
    values = ['25', 'abc', '31', '-', '40']

    print('--- return_exceptions=False ---')

    try:
        results = await asyncio.gather(
            *(parse_age(value) for value in values)
        )
        print(results)

    except ValueError as error:
        print(f'Caught ValueError: {error}')

    print('\n--- return_exceptions=True ---')

    results = await asyncio.gather(
        *(parse_age(value) for value in values),
        return_exceptions=True
    )

    successful = []
    errors = []

    for result in results:
        if isinstance(result, Exception):
            errors.append(result)
        else:
            successful.append(result)

    print(f'Results: {results}')
    print(f'Successful: {successful}')
    print(f'Errors count: {len(errors)}')

    print('\n--- Failed values ---')

    for index, result in enumerate(results):
        if isinstance(result, Exception):
            print(
                f"'{values[index]}' -> "
                f'{type(result).__name__}'
            )


if __name__ == '__main__':
    asyncio.run(main())


# Task 3

import aiohttp

async def fetch_post(session, post_id):
    url = f'https://jsonplaceholder.typicode.com/posts/{post_id}'

    async with session.get(url) as response:
        response.raise_for_status()
        data = await response.json()
        return data['title']


async def main():
    timeout = aiohttp.ClientTimeout(total=10)

    async with aiohttp.ClientSession(timeout=timeout) as session:

        print('--- Sequential requests ---')

        start = time.perf_counter()

        sequential_titles = []

        for post_id in range(1, 51):
            title = await fetch_post(session, post_id)
            sequential_titles.append(title)

        sequential_time = time.perf_counter() - start

        print(f'Successful: {len(sequential_titles)}')
        print(f'Time: {sequential_time:.2f} seconds')

        print('\n--- Concurrent requests ---')

        start = time.perf_counter()

        concurrent_titles = await asyncio.gather(
            *(fetch_post(session, post_id) for post_id in range(1, 51))
        )

        concurrent_time = time.perf_counter() - start

        print(f'Successful: {len(concurrent_titles)}')
        print(f'Time: {concurrent_time:.2f} seconds')

        print(
            f'Same results: '
            f'{sequential_titles == concurrent_titles}'
        )

        print('\n--- Failed requests ---')

        post_ids = list(range(1, 51)) + [9999, 10000]

        results = await asyncio.gather(
            *(fetch_post(session, post_id) for post_id in post_ids),
            return_exceptions=True
        )

        successful = []
        errors = []

        for result in results:
            if isinstance(result, Exception):
                errors.append(result)
            else:
                successful.append(result)

        print(f'Successful: {len(successful)}')
        print(f'Failed: {len(errors)}')

        for post_id, result in zip(post_ids, results):
            if isinstance(result, aiohttp.ClientResponseError):
                print(f'post {post_id} -> {result.status}')

        print('\n--- Time comparison ---')
        print(f'Sequential: {sequential_time:.2f} seconds')
        print(f'Concurrent: {concurrent_time:.2f} seconds')


if __name__ == '__main__':
    asyncio.run(main())
