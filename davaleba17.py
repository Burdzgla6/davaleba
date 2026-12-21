import json
import requests
from pydantic import BaseModel, ValidationError


BASE_URL = 'https://6b26b5cc15c95b15f6100219.mockapi.io/api/v1'


# Task 1 - JSON and Pydantic

class BookIn(BaseModel):
    title: str
    author: str
    year: int
    genre: str
    pages: int
    price: float
    in_stock: bool


class Book(BookIn):
    id: str


with open('books.json', 'r', encoding='utf-8') as file:
    books_data = json.load(file)

print(f'Total books: {len(books_data)}')

for i, record in enumerate(books_data[:3], start=1):
    title = record['title']
    print(f'{i}. {title}')

books = []

for i, record in enumerate(books_data, start=1):
    try:
        books.append(BookIn.model_validate(record))
    except ValidationError as error:
        print(f'Invalid record {i}: {error}')

print(f'Validation successful: {len(books)} records')


# Task 2 - POST, Task 3 - GET, Task 4 - Params, Task 5 - PUT, Task 6 - DELETE

class BookAPI:

    def __init__(self, base_url, timeout=10):
        self.base_url = base_url
        self.timeout = timeout

    def upload_books(self, books):
        uploaded = []
        failed = 0

        for i, book in enumerate(books, start=1):
            try:
                response = requests.post(
                    f'{self.base_url}/books',
                    json=book.model_dump(),
                    timeout=self.timeout
                )
                response.raise_for_status()
                created = Book.model_validate(response.json())
                uploaded.append(created)
                print(f'Uploaded: {i} - {created.title} (id={created.id})')

            except (requests.exceptions.HTTPError,
                    requests.exceptions.Timeout,
                    requests.exceptions.ConnectionError) as error:
                failed += 1
                print(f'Failed to upload {book.title}: {error}')

        print(f'Total uploaded: {len(uploaded)}, failed: {failed}')
        return uploaded

    def get_books(self):
        response = requests.get(
            f'{self.base_url}/books',
            timeout=self.timeout
        )
        response.raise_for_status()
        return [Book.model_validate(book) for book in response.json()]

    def get_book(self, book_id):
        try:
            response = requests.get(
                f'{self.base_url}/books/{book_id}',
                timeout=self.timeout
            )
            response.raise_for_status()
            return Book.model_validate(response.json())

        except requests.exceptions.HTTPError as error:
            print(error)
            return None

    def get_books_page(self, page, limit):
        try:
            response = requests.get(
                f'{self.base_url}/books',
                params={'page': page, 'limit': limit},
                timeout=self.timeout
            )
            response.raise_for_status()
            return [Book.model_validate(book) for book in response.json()]

        except requests.exceptions.HTTPError as error:
            print(error)
            return []

    def find_by_genre(self, genre):
        try:
            response = requests.get(
                f'{self.base_url}/books',
                params={'genre': genre},
                timeout=self.timeout
            )
            response.raise_for_status()
            return [Book.model_validate(book) for book in response.json()]

        except requests.exceptions.HTTPError as error:
            print(error)
            return []

    def update_book(self, book_id, data):
        try:
            response = requests.put(
                f'{self.base_url}/books/{book_id}',
                json=data,
                timeout=self.timeout
            )
            response.raise_for_status()
            return Book.model_validate(response.json())

        except (requests.exceptions.HTTPError,
                requests.exceptions.Timeout,
                requests.exceptions.ConnectionError) as error:
            print(error)
            return None

    def delete_book(self, book_id):
        try:
            response = requests.delete(
                f'{self.base_url}/books/{book_id}',
                timeout=self.timeout
            )
            response.raise_for_status()
            print(f'Book {book_id} deleted')
            return True

        except requests.exceptions.HTTPError as error:
            print(f'HTTP error: {error}')
        except requests.exceptions.Timeout:
            print(f'Timeout deleting book {book_id}')
        except requests.exceptions.ConnectionError:
            print(f'Connection error deleting book {book_id}')

        return False


api = BookAPI(BASE_URL)


# Task 2 - Upload books once

# uploaded_books = api.upload_books(books)


# Task 3 - GET

server_books = api.get_books()
print(f'Total books: {len(server_books)}')

for book in server_books[:5]:
    print(book.id, book.title)

print(api.get_book(7))
print(api.get_book(9999))


# Task 4 - Pagination and Genre Search

for book in api.get_books_page(1, 3):
    print(book.id, book.title)

for book in api.get_books_page(2, 3):
    print(book.id, book.title)

print([book.title for book in api.find_by_genre('fantasy')])
print(api.find_by_genre('nonexistent genre'))


# Task 5 - PUT and Discount

# print(api.update_book(7, {'price': 19.99}))
# print(api.get_book(7))
# print(api.update_book(9999, {'price': 10}))

# changed = 0
# for book in api.get_books():
#     if book.year < 1950:
#         price = round(book.price * 0.8, 2)
#         if api.update_book(book.id, {'price': price}) is not None:
#             changed += 1
# print(f'Discount applied to {changed} books')


# Task 6 - DELETE

# print(api.delete_book(1))
# print(api.get_book(1))
# print(api.delete_book(9999))

# deleted = 0
# for book in api.get_books():
#     if not book.in_stock and api.delete_book(book.id):
#         deleted += 1
# print(f'Deleted out-of-stock books: {deleted}')

# print(f'Books remaining: {len(api.get_books())}')


# Timeout Test

short_api = BookAPI(BASE_URL, timeout=0.001)

try:
    short_api.get_books()
except requests.exceptions.Timeout:
    print('Timeout test: request exceeded 0.001 seconds')
except requests.exceptions.RequestException as error:
    print(f'Request error: {error}')
else:
    print('Request completed within 0.001 seconds')