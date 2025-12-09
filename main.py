"""
Multi-Utility Python Program
Tools included:
1. Word Frequency Counter
2. Balanced Bracket Checker
3. Library Manager (Add/Search/Borrow/Return)
4. LIS (Longest Increasing Subsequence) Length
5. URL Shortener (with JSON persistence)
6. Basic Calculator storing history

"""

import os
import json
import hashlib
import bisect
import random
import string
import re

# ---------------------- JSON Storage ----------------------
DATA_PATH = os.path.join(os.path.dirname(__file__), "data")
os.makedirs(DATA_PATH, exist_ok=True)

BOOKS_DB = os.path.join(DATA_PATH, "books.json")
URL_DB = os.path.join(DATA_PATH, "urls.json")
HISTORY_DB = os.path.join(DATA_PATH, "history.json")


def load_data(file_path, default):
    if not os.path.exists(file_path):
        with open(file_path, "w") as f:
            json.dump(default, f, indent=2)
        return default
    with open(file_path, "r") as f:
        return json.load(f)


def save_data(file_path, data):
    with open(file_path, "w") as f:
        json.dump(data, f, indent=2)


# ----------------------  Word Frequency ----------------------
def word_frequency(text):
    words = re.findall(r"[A-Za-z0-9']+", text.lower())
    freq = {}

    for w in words:
        freq[w] = freq.get(w, 0) + 1

    # Sort: highest frequency first, alphabet next
    return sorted(freq.items(), key=lambda x: (-x[1], x[0]))


# ----------------------  Bracket Checker ----------------------
def check_brackets(s):
    opening = "([{"
    match = {')': '(', ']': '[', '}': '{'}
    stack = []
    for ch in s:
        if ch in opening:
            stack.append(ch)
        elif ch in match:
            if not stack or stack[-1] != match[ch]:
                return False
            stack.pop()
    return not stack


# ----------------------  Library Manager ----------------------
def init_books():
    return load_data(BOOKS_DB, {"books": []})


def add_book(title, author, copies):
    db = init_books()
    uid = hashlib.sha1((title + author).encode()).hexdigest()[:8]

    book = {"id": uid, "title": title, "author": author, "copies": copies, "borrowed": 0}
    db["books"].append(book)

    save_data(BOOKS_DB, db)
    return book


def search_book(text):
    text = text.lower()
    db = init_books()

    return [
        b for b in db["books"]
        if text in b["title"].lower() or text in b["author"].lower() or text == b["id"].lower()
    ]


def borrow_book(book_id):
    db = init_books()
    for b in db["books"]:
        if b["id"] == book_id:
            if b["borrowed"] < b["copies"]:
                b["borrowed"] += 1
                save_data(BOOKS_DB, db)
                return True, " Book borrowed successfully!"
            return False, "No copies available!"
    return False, " Book ID not found!"


def return_book(book_id):
    db = init_books()
    for b in db["books"]:
        if b["id"] == book_id:
            if b["borrowed"] > 0:
                b["borrowed"] -= 1
                save_data(BOOKS_DB, db)
                return True, "Returned successfully!"
            return False, " No borrowed copies to return!"
    return False, " Book ID not found!"


# ----------------------  LIS ----------------------
def lis_length(arr):
    lis = []
    for x in arr:
        pos = bisect.bisect_left(lis, x)
        if pos == len(lis):
            lis.append(x)
        else:
            lis[pos] = x
    return len(lis)


# ---------------------- URL Shortener ----------------------
def init_urls():
    data = load_data(URL_DB, {"urls": {}})

    # In case old file used "map"
    if "map" in data:
        data["urls"] = data.pop("map")
        save_data(URL_DB, data)

    return data


def gen_code():
    chars = string.ascii_letters + string.digits
    return ''.join(random.choice(chars) for _ in range(6))


def shorten_url(url):
    db = init_urls()
    while True:
        code = gen_code()
        if code not in db["urls"]:
            db["urls"][code] = url
            save_data(URL_DB, db)
            return code


def redirect_url(code):
    db = init_urls()
    return db["urls"].get(code)


# ---------------------- Calculator ----------------------
def init_history():
    return load_data(HISTORY_DB, {"calc": []})


def calc(expr):
    result = eval(expr, {"__builtins__": None}, {})
    db = init_history()
    db["calc"].append({"expr": expr, "result": result})
    save_data(HISTORY_DB, db)
    return result


# ---------------------- Main Menu ----------------------
def start():
    while True:
        print("\n-------------------- MENU -------------------")
        print("1) Word Frequency Counter")
        print("2) Bracket Validator")
        print("3) Library Manager")
        print("4) LIS Length")
        print("5) URL Shortener")
        print("6) Calculator")
        print("0) Exit")

        option = input("Enter Choice: ").strip()

        if option == "0":
            print("\n Thank you for using the application!")
            break

        # Word Frequency
        elif option == "1":
            text = input("\nEnter any paragraph: ")
            for w, c in word_frequency(text):
                print(f"{w}: {c}")

        # Bracket Validation
        elif option == "2":
            s = input("\nEnter expression: ")
            print("Valid!" if check_brackets(s) else "Invalid!")

        # Library System
        elif option == "3":
            print("\n--- Library ---")
            print("a) Add Book")
            print("b) Search Book")
            print("c) Borrow Book")
            print("d) Return Book")
            sub = input("Pick: ").strip().lower()

            if sub == "a":
                t = input("Title: ")
                a = input("Author: ")
                c = int(input("Copies: "))
                print(add_book(t, a, c))

            elif sub == "b":
                q = input("Search (title/author/id): ")
                res = search_book(q)
                print("\nResults:")
                for b in res:
                    print(b)
                if not res:
                    print("No books found")

            elif sub == "c":
                bid = input("Book ID: ")
                print(borrow_book(bid)[1])

            elif sub == "d":
                bid = input("Book ID: ")
                print(return_book(bid)[1])

        # LIS
        elif option == "4":
            arr = list(map(int, input("Enter numbers: ").split()))
            print("LIS length:", lis_length(arr))

        # URL Shortener
        elif option == "5":
            print("a) Create Short URL")
            print("b) Redirect Code")
            sub = input("Pick: ").strip().lower()

            if sub == "a":
                url = input("Enter URL: ")
                print("Short Code:", shorten_url(url))

            elif sub == "b":
                code = input("Enter Code: ")
                print("URL:", redirect_url(code))

        # Calculator
        elif option == "6":
            expr = input("Enter expression (e.g. 2+5*3): ")
            try:
                print("Result:", calc(expr))
            except Exception:
                print("Invalid Expression!")

        else:
            print("Invalid option! Try again.")


if __name__ == "__main__":
    start()
