import os
import sys
import math
import time
import secrets
import platform
import random
import re
from collections import Counter
import statistics
import shutil
from pathlib import Path
from datetime import datetime
import calendar
from urllib.parse import urlparse, quote
from urllib.request import Request, urlopen
import string
import qrcode
import wikipedia
import speedtest
import psutil
import numpy as np
import matplotlib.pyplot as plt

todos = []
notes = []
remainders = []

def heading(heading):
    print("\n" + "=" * 50)
    print(heading.upper())
    print("=" * 50)
    print()

# Maths

def addition():
    heading("Addition")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))
    print("Result:", a + b)

def subtraction():
    heading("Subtraction")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))
    print("Result:", a - b)

def multiplication():
    heading("Multiplication")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))
    print("Result:", a * b)

def division():
    heading("Division")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))
    if b == 0:
        print("Division by zero is not possible.")
    else:
        print("Result:", a / b)

def modulus():
    heading("Modulus")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))
    print("Result:", a % b)

def power_calculator():
    heading("Power Calculator")
    base = float(input("Base: "))
    exponent = float(input("Exponent: "))
    print("Result:", base ** exponent)

def square_root():
    heading("Square Root Calculator")
    number = float(input("Number: "))
    if number < 0:
        print("Negative number has no real square root.")
    else:
        print("Result:", number ** 0.5)

def percentage():
    heading("Percentage Calculator")
    print("1. Find percentage of a number")
    print("2. Find what percentage one number is of another")
    print("3. Percentage change")
    choice = input("Choose: ")

    if choice == "1":
        number = float(input("Number: "))
        percent = float(input("Percentage: "))
        print("Result:", number * percent / 100)

    elif choice == "2":
        part = float(input("Part: "))
        total = float(input("Total: "))
        if total == 0:
            print("Total cannot be zero.")
        else:
            print("Percentage:", part / total * 100, "%")

    elif choice == "3":
        old = float(input("Original Value: "))
        new = float(input("New Value: "))
        if old == 0:
            print("Original cannot be zero.")
        else:
            print("Percentage change:", (new - old) / abs(old) * 100, "%")

    else:
        print("Invalid Choice")

def gcd_lcm():
    heading("GCD and LCM Calculator")
    a = int(input("First Integer: "))
    b = int(input("Second Integer: "))
    gcd = math.gcd(a, b)
    lcm = abs(a * b) // gcd if gcd else 0
    print("GCD:", gcd)
    print("LCM", lcm)

def mean_median_mode():
    heading("Mean, Median and Mode")
    inp = input("Enter numbers seperated by commas or spaces: ")

    try:
        numbers = [float(x) for x in re.split(r"[\s,]+", inp.strip()) if x]
    except ValueError:
        print("Invalid list")
        return

    if not numbers:
        print("No numbers entered.")
        return

    counts = Counter(numbers)
    high = max(counts.values())
    modes = [n for n, count in counts.items() if count == high]

    print("Mean:", statistics.mean(numbers))
    print("Median:", statistics.median(numbers))
    print("Mode:", modes if high > 1 else "No mode found")

def prime_finder():
    heading("Prime Number Finder")
    number = int(input("Enter an integer: "))

    if number < 2:
        print("Not a prime number")
        return

    prime = all(number % i != 0 for i in range(2, int(number ** 0.5) + 1))
    if prime:
        print("Prime Number")
    else:
        print("Not a prime number")

def factor_finder():
    heading("Factor Finder")
    number = int(input("Enter a positive integer: "))

    if number <= 0:
        print("Enter a positive integer.")
        return

    factors = []
    for i in range(1, int(number ** 0.5) + 1):
        if number % i == 0:
            factors.append(i)
            if i != number // i:
                factors.append(number // i)

    print("Factors:", sorted(factors))

def number_system_convertor():
    heading("Number System Converter")
    print("1. Decimal to other systems")
    print("2. Other systems to decimal")
    choice = input("Choice: ")

    if choice == "1":
        number = int(input("Decimal number: "))
        print("Binary:", bin(number))
        print("Octal:", oct(number))
        print("Hexadecimal:", hex(number))

    elif choice == "2":
        value = input("Enter number: ")
        base = int(input("Original base (2, 8 or 16): "))

        if base not in (2, 8, 16):
            print("Invalid base")
            return

        print("Decimal:", int(value, base))

    else:
        print("Invalid choice")

def multiplication_table():
    heading("Multiplication Table")
    number = float(input("Enter number: "))
    limit = int(input("Number of multiples: "))

    for i in range(1, limit + 1):
        print(f"{number} x {i} = {number * i}")

def number_comparison():
    heading("Number Comparison")
    a = float(input("First Number: "))
    b = float(input("Second Number: "))

    if a > b:
        print("First number is bigger.")
    elif b > a:
        print("Second number is bigger.")
    else:
        print("Both numbers are equal.")

def ap_calculator():
    heading("Arithmetic Progression Calculator")

    a = float(input("First term: "))
    d = float(input("Common difference: "))
    n = int(input("Number of terms: "))

    if n <= 0:
        print("Number of terms must be positive.")
        return

    last_term = a + ((n - 1) * d)
    total = (n / 2) * ((2 * a) + ((n - 1) * d))
    terms = []

    for i in range(1, n+1):
        terms.append(a + ((i-1)*d))

    print(f"\nTerms: {terms}")
    print(f"Last term: {last_term}")
    print(f"Sum of all terms: {total}")

def gp_calculator():
    heading("Geometric Progression Calculator")

    a = float(input("First term: "))
    r = float(input("Common ratio: "))
    n = int(input("Number of terms: "))

    if n <= 0:
        print("Number of terms must be positive")
        return

    last_term = a * (r ** (n - 1))

    terms = []

    for i in range(1, n+1):
        terms.append(a * (r**(i-1)))

    if r == 1:
        total = n * a
    elif r < 1:
        total = a * ((1 - (r ** n)) / (1 - r))
    else:
        total = a * (((r ** n) - 1) / (r - 1))

    print(f"\nTerms: {terms}")
    print(f"Last term: {last_term}")
    print(f"Sum of terms: {total}")

def hp_calculator():
    heading("Harmonic Progression Calculator")

    a = float(input("First term: "))
    d = float(input("Common difference of corresponding AP: "))
    n = int(input("Number of terms: "))

    if n <= 0:
        print("NUmber of terms should be positive")
        return

    terms = []

    for i in range(1, (n+1)):
        denominator = a + (i - 1) * (d)

        if denominator == 0:
            print("HP cannot have an undefined term")
            return
        
        terms.append(1 / denominator)

    print(f"\nTerms: {terms}")
    print(f"Sum of terms: {sum(terms)}")

def quadratic_solver():
    heading("Quadratic Equation Solver")

    a = int(input("Coefficient of x²: "))
    b = int(input("Coefficient of x: "))
    c = int(input("Constant: "))

    if a == 0:
        print("Coefficient of x² cannot be zero.")
        return

    discriminant = (b ** 2) - 4 * a * c

    if discriminant > 0:
        root1 = (-b + (discriminant ** 0.5)) / (2 * a)
        root2 = (-b - (discriminant ** 0.5)) / (2 * a)

        print("Two Distinct Real Roots")
        print(f"Root 1: {root1}")
        print(f"Root 2: {root2}")

    elif discriminant == 0:
        root = -b / (2 * a)

        print("Two Equal Real Roots")
        print(f"Root: {root}")

    else:
        real_part = -b / (2 * a)
        imaginary_part =  ((0-discriminant) ** 0.5) / (2 * a)

        print("Two Complex Roots")
        print(f"Root 1: {complex(real_part, imaginary_part)}")
        print(f"Root 2: {complex(real_part, 0-imaginary_part)}")

def permutation_combination():
    heading("Permutation and Combination Calculator")

    n = int(input("Total number of items: "))
    r = int(input("Number of items you want to select/arrange: "))

    permutation = int(math.factorial(n) / math.factorial(n - r))
    combination = int(math.factorial(n) / (math.factorial(r) * math.factorial(n - r)))    

    print(f"\nPermutation (nPr): {permutation}")
    print(f"You can arrange {r} items out of {n} items in {permutation} ways.")

    print(f"\nCombination (nCr): {combination}")
    print(f"You can select {r} items out of {n} items in {combination} ways.")

def binomial_expansion():
    heading("Binomial Expansion")

    a = int(input("Enter a: "))
    b = int(input("Enter b: "))
    n = int(input("Enter power of (a + b): "))

    if n < 0:
        print("print must be positive")
        return

    terms = []

    superscripts = {
        0:"⁰", 1:"¹", 2:"²", 3:"³", 4:"⁴", 5:"⁵", 6:"⁶", 7:"⁷", 8:"⁸", 9:"⁹"
    }

    for r in range(n + 1):
        coefficient = math.comb(n, r) * (a ** (n - r)) * (b ** r)
        x_power = n - r
        y_power = r

        if coefficient == 0:
            continue

        term = str(abs(coefficient))

        if x_power > 0:
            term += "x"
            if x_power > 1:
                term += "".join(superscripts[int(d)] for d in str(x_power))

        if y_power > 0:
            term += "y"
            if y_power > 1:
                term += "".join(superscripts[int(d)] for d in str(y_power))

        if not terms:
            terms.append((" - " if coefficient < 0 else "") + term)
        else:
            terms.append((" - " if coefficient < 0 else " + ") + term)

    expression = "".join(terms) if terms else 0

    print("\nBinomial Expansion")
    print(f"({a}x + {b}y){''.join(superscripts[int(d)] for d in str(n))} = {expression}")

# Text Utils

def word_counter():
    heading("Word Counter")
    text = input("Enter text: ")
    print("Words:", len(text.split()))

def character_counter():
    heading("Character Counter")
    text = input("Enter Text: ")
    print("Including spaces:", len(text))
    print("Excluding spaces:", len(text.replace(" ", "")))

def uppercase_convertor():
    heading("Uppercase Converter")
    text = input("Enter text: ")
    print(text.upper())

def lowercase_convertor():
    heading("Lowercase Converter")
    text = input("Enter text: ")
    print(text.lower())

def titlecase_convertor():
    heading("Titlecase Converter")
    text = input("Enter text: ")
    print(text.title())

def text_reverse():
    heading("Text Reverser")
    text = input("Enter text: ")
    print(text[::-1])

def word_occurence_counter():
    heading("Word Occurrence Counter")
    text = input("Enter text: ").lower()
    word = input("Word to count: ").lower()
    words = re.findall(r"\b[\w']+\b", text)
    print("Occurrences:", words.count(word))

def word_replacer():
    heading("Word Replacer")
    text = input("Enter text: ")
    old = input("Text to replace: ")
    new = input("Replacement: ")
    print(text.replace(old, new))

def text_splitter():
    heading("Text Splitter")
    text = input("Enter text: ")
    seperator = input("Seperator (leave blank for space): ")
    parts = text.split(seperator if seperator else None)

    for i, part in enumerate(parts, 1):
        print(f"{i}. {part}")

def palindrome_checker():
    heading("Palindrome Checker")
    text = input("Enter text: ")
    if text == text[::-1]:
        print("Palindrome")
    else:
        print("Not a palindrome")

# File / Folder Manage

def get_path(prompt="Enter path:"):
    return Path(input(prompt + " ").strip().strip('"'))

def create_file():
    heading("Create file")
    path = get_path()

    try:
        path.parent.mkdir(parents=True, exist_ok=True)
        path.touch(exist_ok=False)
        print("File Created")
    except FileExistsError:
        print("File already exists")

def read_file():
    heading("Read File")
    path = get_path()

    if not path.is_file():
        print("File not found")
        return

    print(path.read_text(encoding="utf-8"))

def edit_file():
    heading("Edit File")
    path = get_path()

    if not path.is_file():
        print("File not found")
        return

    print("Current Content:\n")
    print(path.read_text(encoding="utf-8"))
    print("Enter new content. Type END on a new line to finish.")

    lines = []
    while True:
        line = input()
        if line.lower() == "end":
            break
        lines.append(line)

    path.write_text("\n".join(lines), encoding="utf-8")
    print("File updated.")

def delete_file():
    heading("Delete File")
    path = get_path()

    if path.is_file() and input("Delete this file? (y/n): ").lower() == "y":
        path.unlink()
        print("File deleted permanently.")
    else:
        print("File not deleted.")

def rename_file():
    heading("Rename File Path")
    source = get_path("Current file path:")
    destination = get_path("New file path:")

    if not source.is_file():
        print("File not found.")
    elif destination.exists():
        print("Destination already exists.")
    else:
        source.rename(destination)
        print("File renamed.")

def copy_file():
    heading("Copy File")
    source = get_path("Source file:")
    destination = get_path("Destination path:")

    if not source.is_file():
        print("File not found.")
    elif destination.exists():
        print("Destination already exists.")
    else: 
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(source, destination)
        print("File copied.")

def move_file():
    heading("Move File")
    source = get_path("Source file:")
    destination = get_path("Desination path:")

    if not source.is_file():
        print("File not found.")
    elif destination.exists():
        print("Destination already exists.")
    else:
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.move(str(source), str(destination))
        print("Moved file.")

def create_folder():
    heading("Create Folder")
    path = get_path()

    try:
        path.mkdir(parents=True, exist_ok=False)
        print("Folder created.")
    except FileExistsError:
        print("Folder already exists.")

def delete_folder():
    heading("Delete Folder")
    path = get_path()

    if not path.is_dir():
        print("Folder not found")
        return

    if input("Delete folder and everything inside? (y/n)").lower() == "y":
        shutil.rmtree(path)
        print("Folder deleted.")

def file_info():
    heading("File Information Viewer")
    path = get_path()

    if not path.is_file():
        print("File not found")
        return

    stats = path.stat()
    print("Name:", path.name)
    print("Location:", path.resolve())
    print("Extension:", path.suffix)
    print("Size:", stats.st_size, "bytes")
    print("Created:", datetime.fromtimestamp(stats.st_ctime))
    print("Modified:", datetime.fromtimestamp(stats.st_mtime))

def folder_analyser():
    heading("Folder Analyser")
    path = get_path()

    if not path.is_dir():
        print("Folder not found.")
        return

    files = [p for p in path.iterdir() if p.is_file()]
    folders = [p for p in path.iterdir() if p.is_dir()]

    print("Files:", len(files))
    print("Subfolders:", len(folders))
    print("Size of files:", sum(p.stat().st_size for p in files), "bytes")

def file_extension_finder():
    heading("File Extension Finder")
    path = get_path("Folder Path:")

    if not path.is_dir():
        print("Folder not found.")
        return

    extensions = Counter(
        p.suffix.lower()
        for p in path.iterdir() if p.is_file()
    )

    for extension, count in extensions.most_common():
        print(f"{extension}: {count}")

def file_search():
    heading("File Search Utility")
    folder = get_path("Folder to search:")
    keyword = input("Filename consists: ").lower()

    if not folder.is_dir():
        print("Folder not found.")
        return

    matches = [
        p for p in folder.rglob("*")
        if p.is_file() and keyword in p.name.lower()
    ]

    for path in matches:
        print(path)

    print("Found", len(matches), "file(s).")

def file_organiser():
    heading("File Organiser")
    folder = get_path("Folder to organise:")

    if not folder.is_dir():
        print("Folder not found.")
        return

    files = [p for p in folder.iterdir() if p.is_file()]

    if not files:
        print("No files to organise")
        return

    if input("organise files by extension. (y/n): ").lower() != "y":
        return

    moved = 0

    for file in files:
        extension = file.suffix.lower().lstrip(".")
        target = folder / extension
        target.mkdir(exist_ok=True)
        destination = target / file.name

        if not destination.exists():
            shutil.move(str(file), str(destination))
            moved += 1

    print("Organised", moved, "file(s).")

#Prod Tools

def countdown_timer():
    heading("Countdown Timer")
    hours = int(input("Hours: "))
    minutes = int(input("Minutes: "))
    seconds = int(input("Seconds: "))

    total = hours * 3600 + minutes * 60 + seconds

    if total <= 0:
        print("Enter a positive duration.")
        return

    try:
        while total > 0:
            h, remainder = divmod(total, 3600)
            m, s = divmod(remainder, 60)
            print(f"\r{h:02}:{m:02}:{s:02}", end="", flush=True)
            time.sleep(1)
            total -= 1

        print("\nTimes up!!!")
    except KeyboardInterrupt:
        print("\nTimer stopped.")

def stopwatch():
    heading("Stopwatch")
    input("Press ENTER to start. ")
    start = time.monotonic()
    input("Running Press Enter to stop. ")
    print(f"Elapsed time: {time.monotonic() - start:.2f} seconds")

def current_time():
    heading("Current Time")
    print(datetime.now().strftime("%I:%M:%S%p"))

def current_date():
    heading("Current Date")
    print(datetime.now().strftime("%A, %d %B %Y"))

def monthly_calendar():
    heading("Monthly Calendar")
    year = int(input("Year: "))
    month = int(input("Month (1-12): "))
    print(calendar.month(year, month))

def yearly_calendar():
    heading("Yearly Calendar")
    year = int(input("Year: "))
    print(calendar.calendar(year))

def todo_manager():
    heading("To-do List Manager")

    while True:
        print("\n1. View tasks\n2. Add task\n3. Complete task\n4. Delete task\n5. Back")
        choice = input("Choose: ")
        if choice == "1":
            for i, task in enumerate(todos, 1):
                status = "Done" if task["done"] else "Pending"
                print(f"{i}. [{status}] {task['text']}")
            if not todos:
                print("No tasks.")

        elif choice == "2":
            task = input("Enter task: ").strip()
            if task:
                todos.append({"text":task, "done":False})
                print("Task added.")

        elif choice == "3":
            index = int(input("Task number: ")) - 1
            if 0 <= index < len(todos):
                todos[index]["done"] = True
                print("Task completed.")
            else:
                print("Invalid task number")

        elif choice == "4":
            index = int(input("Task number: ")) - 1
            if 0 <= index < len(todos):
                todos.pop(index)
                print("Task deleted.")
            else:
                print("Invalid task number")

        elif choice == "5":
            break

        else:
            print("Invalid choice.")

def note_manager():
    heading("Notes Manager")

    while True:
        print("\n1. View notes\n2. Add note\n3. Delete note\n4. Back")
        choice = input("Choose: ")

        if choice == "1":
            for i, note in enumerate(notes, 1):
                print(f"{i}. {note}")
            if not notes:
                print("No notes.")

        elif choice == "2":
            note = input("Enter note: ")
            if note:
                notes.append(note)
                print("Note saved.")

        elif choice == "3":
            index = int(input("Note number: ")) - 1
            if 0 <= index < len(notes):
                notes.pop(index)
                print("Note deleted.")
            else:
                print("Invalid note number.")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")

def study_timer():
    heading("Study Timer")
    minutes = int(input("Study duration in minutes: "))

    if minutes <= 0:
        print("Enter a positive duration.")
        return

    print("Study session started.")
    time.sleep(minutes * 60)
    print("Study session completed!")

def random_item_picker():
    heading("Random Item Picker")
    items = [x.strip() for x in input("Enter items seperated by commas: ").split(",") if x.strip()]

    if items:
        print("Selected: ", random.choice(items))
    else:
        print("No items entered.")

def remainder_manager():
    heading("Remainder Manager")

    while True:
        print("\n1. View remainders\n2. Add remainder\n3. Delete remainder\n4. Back")
        choice = input("Choose: ")

        if choice == "1":
            for i, remainder in enumerate(remainders, 1):
                print(f"{i}.{remainder['text']} - {remainder['time']}")
            if not remainders:
                print("No remainders.")

        elif choice == "2":
            text = input("Remainder: ").strip()
            when = input("Date and time (YYYY-MM-DD HH:MM): ").strip()
            datetime.strptime(when, "%Y-%m-%d %H:%M")

            if text:
                remainders.append({"text":text, "time":when})
                print("Remainder saved.")

        elif choice == "3":
            index = int(input("Remainder number: ")) - 1
            if 0 <= index < len(remainders):
                remainders.pop(index)
                print("Remainder deleted.")
            else:
                print("Invalid remainder number")

        elif choice == "4":
            break

        else:
            print("Invalid choice.")

# Rand Gens

def password_generator():
    heading("Password Generator")
    length = int(input("Password length: "))

    if not 1 <= length <= 1000:
        print("Choose a length between 1 and 1000.")
        return

    characters = string.ascii_letters    + string.digits + string.punctuation
    print("Generated passord:", "".join(secrets.choice(characters) for i in range(length)))

def random_number_generator():
    heading("Random Number Generator")
    minimum = int(input("Minimum: "))
    maximum = int(input("Maximum: "))

    if minimum > maximum:
        print("Invalid range.")
        return

    print("Random number:", random.randint(minimum, maximum))

def dice_roller():
    heading("Dice Roller")
    sides = int(input("Number of sides: "))
    count = int(input("Number of dices: "))

    if sides < 2 or count < 1:
        print("Invalid dice")
        return

    rolls = [random.randint(1, sides) for i in range(count)]
    print("Rolls:",rolls)
    print("Total:", sum(rolls))

def coin_toss():
    heading("Coin Tosser")
    print(random.choice(["Heads", "Tails"]))

def card_shuffler():
    heading("Card Shuffler")
    suits = ["Hearts", "Diamonds", "Clubs", "Spades"]
    ranks = ["Ace", "2", "3", "4", "5", "6", "7", "8", "9", "10", "Jack", "Queen", "King"]
    deck = [f"{rank} of {suit}" for suit in suits for rank in ranks]
    random.shuffle(deck)

    for i, card in enumerate(deck, 1):
        print(f"{i:02}. {card}")

def username_generator():
    heading("Username Generator")
    name = input("Enter a name/keyword: ").strip().lower()

    if not name:
        print("Enter a keyword.")
        return

    endings = ["official", "off", "dev", "pro", "og", "online", "fr"]

    for i in range(5):
        print(name.replace(" " , "") + random.choice(endings) + str(random.randint(10, 9999)))

def qr_generator():
    heading("QR Code Generator")
    content = input("Enter text or URL: ")

    image = qrcode.make(content)
    filename = input("Save as: ").strip()
    image.save(filename)
    print("QR code saved:", Path(filename).resolve())

def password_strength_checker():
    heading("Password Strength Checker")
    password = input("Enter password: ")
    print()

    checks = [
        len(password) >= 8,
        len(password) >= 12,
        any(c.islower() for c in password),
        any(c.isupper() for c in password),
        any(c.isdigit() for c in password),
        any(not c.isalnum() for c in password)
    ]

    labels = [
        "Atleast 8 characters", "Atleast 12 characters", "Lowercase letters", "Uppercase letters", "Numbers", "Special characters"
    ]

    for passed, label in zip(checks, labels):
        print(("[✓]" if passed else "[ ]") + " " + label)

    score = sum(checks)
    print("Estimated strength:", "Weak" if score <= 2 else "Moderate" if score <= 4 else "Strong")

# Internet and info

def url_validator():
    heading("URL Validator")
    url = input("Enter URL: ").strip()
    parsed = urlparse(url)

    valid = parsed.scheme in ("http", "https") and bool(parsed.netloc)
    print("Valid URL" if valid else "Invalid URL")

def website_checker():
    heading("Website Availability Checker")
    url = input("Enter website URL: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    try:
        request = Request(url, method="HEAD", headers={"User-Agent": "TaskMaster"})
        with urlopen(request, timeout=8) as response:
            print("Website responded.")
            print("HTTP status:", response.status)
    except Exception as error:
        print("Could not confirm website availability", error)

def wikipedia_search():
    heading("Wikipedia Search")
    query = input("Search topic: ").strip()

    try:
        print(wikipedia.summary(query, sentences=5))
    except Exception as error:
        print("Search failed:", error)

def public_ip_finder():
    heading("Public IP Finder")

    try:
        request = Request("https://api.ipify.org", headers={"User-Agent": "TaskMaster"})
        with urlopen(request, timeout=8) as response:
            print("Public IP:", response.read().decode().strip())
    except Exception as error:
        print("Could not retrieve public IP:", error)

def url_shortener():
    heading("URL Shortener")
    url = input("Enter URL: ").strip()

    if not url.startswith(("http://", "https://")):
        url = "https://" + url

    if not urlparse(url).netloc:
        print("Invalid URL.")
        return

    try:
        request = Request(
            "https://tinyurl.com/api-create.php?url=" + quote(url, safe=""),
            headers={"User-Agent":"TaskMaster"}
        )
        with urlopen(request, timeout=10) as response:
            print("Short URL:", response.read().decode().strip())
    except Exception as error:
        print("URL shortening failed:", error)

def internet_speed_test():
    try:
        heading("Internet Speed Test")
        tester = speedtest.Speedtest()
        tester.get_best_server()

        print("Testing download speed...")
        download = tester.download() / 1_000_000

        print("Testing upload speed...")
        upload = tester.upload() / 1_000_000

        print(f"Download: {download:.2f} Mbps")
        print(f"Upload: {upload:.2f} Mbps")
        print(f"Ping: {tester.results.ping:.2f} ms")
    except Exception as error:
        print("Speed test failed:", error)

# Scientific and edu

def temperature_convertor():
    heading("Temperature Convertor")
    value = float(input("Enter temperature: "))

    print("1. Celsius to Fahrenheit")
    print("2. Fahrenheit to Celsius")
    print("3. Celsius to Kelvin")
    print("4. Kelvin to Celsius")
    choice = input("Choose: ")

    if choice == "1":
        print(f"Result: {round(value * 9 / 5 + 32, 3)} °F")
    elif choice == "2":
        print(f"Result: {round((value - 32) * 5 / 9, 3)} °C")
    elif choice == "3":
        print(f"Result: {round(value + 273.15, 3)} K")
    elif choice == "4":
        print(f"Result: {round(value - 273.15, 3)} °C")
    else:
        print("Invalid choice")

def length_convertor():
    heading("Length Convertor")

    units = {
        "mm":0.001, "cm":0.01, "m":1,
        "km":1000, "inch":0.0254, "ft":0.3048,
        "yard":0.9144, "mile":1609.344
    }

    value = float(input("Value: "))
    source = input("From unit: ").lower()
    target = input("To unit: ").lower()

    if source not in units or target not in units:
        print("Unknown unit.")
        return

    print("Result:", round(value * units[source] / units[target], 3), target)

def weight_convertor():
    heading("Weight Convertor")

    units = {
        "mg":0.001, "g":1, "kg":1000,
        "tonne":1_000_000, "lb":453.59, "oz":28.349
    }

    value = float(input("Value: "))
    source = input("From unit: ").lower()
    target = input("To unit: ").lower()

    if source not in units or target not in units:
        print("Unit unknown.")
        return

    print("Result:", round(value * units[source] / units[target], 3), target)

def speed_convertor():
    heading("Speed Convertor")
    units = {
        "m/s":1, "km/h": 1 / 3.6,
        "mph":0.447, "knot":0.514
    }

    value = float(input("Value: "))
    source = input("From unit: ").lower()
    target = input("To unit: ").lower()

    if source not in units or target not in units:
        print("Unknown unit.")
        return

    print("Result:", round(value * units[source] / units[target], 3), target)

def area_calculator():
    heading("Area Calculator")
    print("1. Square")
    print("2. Rectangle")
    print("3. Triangle")
    print("4. Circle")
    print("5. Trapezium")
    
    choice = input("Choose: ")

    if choice == "1":
        side = float(input("Side: "))
        result = side * side
    elif choice == "2":
        length = float(input("Length: "))
        breadth = float(input("Breadth: "))
        result = length * breadth
    elif choice == "3":
        base = float(input("Base: "))
        height = float(input("Height: "))
        result = 0.5 * base * height
    elif choice == "4":
        radius = float(input("Radius: "))
        result = math.pi * radius * radius
    elif choice == "5":
        a = float(input("First parallel side: "))
        b = float(input("Second parallel side: "))
        height = float(input("Height: "))
        result = 0.5 * (a + b) * height
    else:
        print("Invalid choice.")
        return

    print("Area:", round(result, 3), "square units")

def volume_calculator():
    heading("Volume Calculator")
    print("1. Cube")
    print("2. Cuboid")
    print("3. Sphere")
    print("4. Cylinder")
    print("5. Cone")

    choice = input("Choose: ")

    if choice == "1":
        side = float(input("Side: "))
        result = side * side * side
    elif choice == "2":
        length = float(input("Length: "))
        breadth = float(input("Breadth: "))
        height = float(input("Height: "))
        result = length * breadth * height
    elif choice == "3":
        radius = float(input("Radius: "))
        result = 4 / 3 * math.pi * radius * radius * radius
    elif choice == "4":
        radius = float(input("Radius: "))
        height = float(input("Height: "))
        result = math.pi * radius * radius * height
    elif choice == "5":
        radius = float(input("Radius: "))
        height = float(input("Height: "))
        result = math.pi * radius * radius * height / 3
    else:
        print("Invalid choice.")
        return

    print("Result:", round(result, 3), "cubic units")

def geometry_calculator():
    heading("Geometry Calculator")

    print("1. Pythagoreas theorem")
    print("2. Circumference of a circle")
    print("3. Perimeter of a rectangle")
    print("4. Perimeter of a square")
    print("5. Diagonal of a rectangle")

    choice = input("Choose: ")

    if choice == "1":
        a = float(input("First shorter side: "))
        b = float(input("Second shorter side: "))
        result = (a * a + b * b) ** 0.5
    elif choice == "2":
        radius = float(input("Radius: "))
        result = 2 * math.pi * radius
    elif choice == "3":
        length = float(input("Length: "))
        breadth = float(input("Breadth: "))
        result = 2 * (length + breadth)
    elif choice == "4":
        side = float(input("Side: "))
        result = 4 * side
    elif choice == "5":
        length = float(input("Length: "))
        breadth = float(input("Breadth: "))
        result = (length * length + breadth * breadth) ** 0.5
    else:
        print("Invalid choice")
        return

    print("Result:", round(result, 3), "units")

# System utils

def system_information():
    heading("System Information")

    print("Operating system:", platform.system())
    print("OS version:", platform.version())
    print("Machine:", platform.machine())
    print("Processor:", platform.processor())
    print("Python version:", sys.version.split()[0])
    print("Computer name:", platform.node())
    print("Current directory:", Path.cwd())

def ram_usage():
    heading("RAM Usage Checker")

    memory = psutil.virtual_memory()
    print(f"Total RAM: {memory.total / (1024 ** 3):.2f} GB")
    print(f"Used RAM: {memory.used / (1024 ** 3):.2f} GB")
    print(f"Available RAM: {memory.available / (1024 ** 3):.2f} GB")
    print(f"RAM usage: {memory.percent}%")

def cpu_information():
    heading("CPU Information Viewer")
    print("Processor:", platform.processor())
    print("Logical CPU cores:", os.cpu_count())

    print("CPU usage:", psutil.cpu_percent(interval=1), "%")
    print("Physical cores:", psutil.cpu_count(logical=False))

def storage_information():
    heading("Storage Information Viewer")
    path = Path(input("Drive of folder path: ").strip())

    try:
        usage = shutil.disk_usage(path)
        print("Total:", round(usage.total / (1024 ** 3), 2), "GB")
        print("Used:", round(usage.used / (1024 ** 3), 2), "GB")
        print("Free:", round(usage.free / (1024 ** 3), 2), "GB")
        print("Usage:", round(usage.used / usage.total * 100, 2), "%")
    except OSError as error:
        print("Error:", error)

def system_uptime():
    heading("System Uptime Checker")

    boot = datetime.fromtimestamp(psutil.boot_time())
    print("System started:", boot)
    print("Uptime:", datetime.now() - boot)

def directory_size():
    heading("Directory Size Calculator")
    folder = get_path("Folder path:")

    if not folder.is_dir():
        print("Folder not found")
        return

    total = 0
    count = 0

    for path in folder.rglob("*"):
        if path.is_file():
            try:
                total += path.stat().st_size
                count += 1
            except OSError:
                pass

    print("Files:", count)
    print(f"Total size: {total:,} bytes")

# Graphs

def linear_graph():
    heading("Linear Graph")

    m = float(input("Slope (m): "))
    c = float(input("Y-intercept (c): "))

    x = np.linspace(-10, 10, 400)

    y = (m * x) + c

    plt.plot(x, y, label=f"y = {m}x + {c}")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Linear Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def quadratic_graph():
    heading("Quadratic Graph")

    a = float(input("Coefficient of a: "))
    b = float(input("Coefficient of b: "))
    c = float(input("Constant c: "))

    x = np.linspace(-10, 10, 400)
    y = a * (x ** 2) + b * x + c

    plt.plot(x, y, label=f"y = {a}x² + {b}x + {c}")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Quadratic Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def cubic_graph():
    heading("Cubic Graph")

    a = float(input("Coefficient of a: "))
    b = float(input("Coefficient of b: "))
    c = float(input("Coefficient of c: "))
    d = float(input("Constant d: "))

    x = np.linspace(-10, 10, 400)
    y = a * (x ** 3) + b * (x**2) + c * x + d

    plt.plot(x, y, label="Cubic Function")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Cubic Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def sine_graph():
    heading("Sine Graph")

    a = float(input("Amplitude (a): "))
    b = float(input("Frequency (b): "))

    x = np.linspace(-2*np.pi, 2*np.pi, 400)
    y = a * np.sin(b*x)

    plt.plot(x, y, label="Sine Function")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Sine Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def cosine_graph():
    heading("Cosine Graph")

    a = float(input("Amplitude (a): "))
    b = float(input("Frequency (b): "))

    x = np.linspace(-2*np.pi, 2*np.pi, 400)
    y = a * np.cos(b*x)

    plt.plot(x, y, label="Cosine Function")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Cosine Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def exponential_graph():
    heading("Exponential Graph")

    a = float(input("Coefficient of (a): "))
    b = float(input("Base (b): "))

    if b <= 0:
        print("Positive base")
        return

    x = np.linspace(-5, 5, 400)
    y = a * (b ** x)

    plt.plot(x, y, label=f"y = {a} * {b}ˣ")
    plt.axhline(0, color="black")
    plt.axvline(0, color="black")
    plt.title("Exponential Graph")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.legend()
    plt.show()

def bar_graph():
    heading("Bar Graph")

    count = int(input("Enter number of categories: "))
    labels = []
    values = []

    for i in range(count):
        labels.append(input(f"Enter category {i + 1}: "))
        values.append(float(input(f"Enter value for {labels[i]}: ")))

    plt.bar(labels, values)
    plt.title("Bar Graph")
    plt.xlabel("Categories")
    plt.ylabel("Values")
    plt.show()

def pie_chart():
    heading("Pie Chart")

    count = int(input("Enter number of sections: "))
    labels = []
    values = []

    for i in range(count):
        labels.append(input(f"Enter section {i + 1}: "))
        values.append(float(input(f"Enter value for {labels[i]}: ")))

    if any(value < 0 for value in values):
        print("Value should be positive")
        return

    plt.pie(values, labels=labels, autopct="%1.1f%%")
    plt.title("Pie Chart")
    plt.show()

def histogram():
    heading("Histogram")

    count = int(input("Enter number of values: "))
    values = []

    for i in range(count):
        values.append(float(input(f"Enter value {i + 1}: ")))

    bins = int(input("Enter number of intervals: "))

    if bins <= 0:
        print("Bins must be positive")
        return

    plt.hist(values, bins=bins, edgecolor="black")
    plt.title("Histogram")
    plt.xlabel("Values")
    plt.ylabel("Frequency")
    plt.show()

def scatter_plot():
    heading("Scatter Plot")
    
    count = int(input("Enter number of points: "))
    x_values = []
    y_values = []

    for i in range(count):
        x_values.append(float(input(f"Enter X value {i + 1}: ")))
        y_values.append(float(input(f"Enter Y value {i + 1}: ")))

    plt.scatter(x_values, y_values)
    plt.title("Scatter Plot")
    plt.xlabel("X-axis")
    plt.ylabel("Y-axis")
    plt.show()

def box_plot():
    heading("Box Plot")

    count = int(input("Enter number of values: "))
    values = []

    for i in range(count):
        values.append(float(input(f"Enter value {i + 1}: ")))

    plt.boxplot(values)
    plt.title("Box Plot")
    plt.ylabel("Values")
    plt.show()

def help():
    print("""
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Modulus
6. Power Calculator
7. Square Root
8. Percentage
9. GCD LCM
10. Mean Median Mode
11. Prime Finder
12. Factor Finder
13. Number System Convertor
14. Multiplication Table
15. Number Comparison
16. Word Counter
17. Character Counter
18. Uppercase Convertor
19. Lowercase Convertor
20. Titlecase Convertor
21. Text Reverser
22. Word Occurence Counter
23. Word Replacer
24. Text Splitter
25. Palindrome Checker
26. Create File
27. Read File
28. Edit File
29. Delete File
30. Rename File
31. Copy File
32. Move File
33. Create Folder
34. Delete Folder
35. File Info
36. Folder Analyser
37. File Extension Finder
38. File Search
39. File Organiser
40. Countdown Timer
41. Stopwatch
42. Current Time
43. Current Date
44. Monthly Calendar
45. Yearly Calendar
46. Todo Manager
47. Note Manager
48. Study Timer
49. Random Item Picker
50. Remainder Manager
51. Password Generator
52. Random Number Generator
53. Dice Roller
54. Coin Toss
55. Card Shuffler
56. Username Generator
57. QR Code Generator 
58. Password Strength Checker
59. URL Validator
60. Website Checker
61. Wikipedia Search
62. Public IP Finder
63. URL Shortener
64. Internet Speed Test
65. Temperature Convertor
66. Length Convertor
67. Weight Convertor
68. Speed Convertor
69. Area Calculator
70. Volume Calculator
71. Geometry Calculator
72. System Information
73. RAM Usage
74. CPU Information
75. Storage Information
76. System Uptime Checker
77. Directory Size
78. Linear Graph
79. Quadratic Graph
80. Cubic Graph
81. Sine Graph
82. Cosine Graph
83. Exponential graph
84. Bar Graph
85. Pie Chart
86. Histogram
87. Scatter Plot
88. Box Plot 
89. Help
90. Exit
""")

print("=============================================")
print("================ TASK MASTER ================")
print("=============================================")

while True:
    func = input("\nEnter which function you want to use ('help' for help): ").lower()

    try:
        func = int(func)
    except (TypeError, ValueError):
        pass

    if func in (1, "addition"):
        addition()
    elif func in (2, "subtraction"):
        subtraction()
    elif func in (3, "multiplication"):
        multiplication()
    elif func in (4, "division"):
        division()
    elif func in (5, "modulus"):
        modulus()
    elif func in (6, "power"):
        power_calculator()
    elif func in (7, "square root"):
        square_root()
    elif func in (8, "percentage"):
        percentage()
    elif func in (9, "gcd", "lcm"):
        gcd_lcm()
    elif func in (10, "mean", "median", "mode"):
        mean_median_mode()
    elif func in (11, "prime finder"):
        prime_finder()
    elif func in (12, "factor finder"):
        factor_finder()
    elif func in (13, "number system convertor"):
        number_system_convertor()
    elif func in (14, "multiplication table"):
        multiplication_table()
    elif func in (15, "number comparison"):
        number_comparison()
    elif func in (16, "ap calculator"):
        ap_calculator()
    elif func in (17, "gp calculator"):
        gp_calculator()
    elif func in (18, "hp calculator"):
        hp_calculator()
    elif func in (19, "qudratic solver"):
        quadratic_solver()
    elif func in (20, "permutation", "combination"):
        permutation_combination()
    elif func in (21, "binomial expansion"):
        binomial_expansion()
    elif func in (22, "word counter"):
        word_counter()
    elif func in (23, "character counter"):
        character_counter()
    elif func in (24, "uppercase convertor"):
        uppercase_convertor()
    elif func in (25, "lowercase convertor"):
        lowercase_convertor()
    elif func in (26, "titlecase convertor"):
        titlecase_convertor()
    elif func in (27, "text reverse"):
        text_reverse()
    elif func in (28, "word occurence counter"):
        word_occurence_counter()
    elif func in (29, "word replacer"):
        word_replacer()
    elif func in (30, "text splitter"):
        text_splitter()
    elif func in (31, "palindrome checker"):
        palindrome_checker()
    elif func in (32, "create file"):
        create_file()
    elif func in (33, "read file"):
        read_file()
    elif func in (34, "edit file"):
        edit_file()
    elif func in (35, "delete file"):
        delete_file()
    elif func in (36, "rename file"):
        rename_file()
    elif func in (37, "copy file"):
        copy_file()
    elif func in (38, "move file"):
        move_file()
    elif func in (39, "create folder"):
        create_folder()
    elif func in (40, "delete folder"):
        delete_folder()
    elif func in (41, "file info"):
        file_info()
    elif func in (42, "folder analyser"):
        folder_analyser()
    elif func in (43, "file extension finder"):
        file_extension_finder()
    elif func in (44, "file search"):
        file_search()
    elif func in (45, "file organiser"):
        file_organiser()
    elif func in (46, "countdown timer"):
        countdown_timer()
    elif func in (47, "stopwatch"):
        stopwatch()
    elif func in (48, "current time"):
        current_time()
    elif func in (49, "current date"):
        current_date()
    elif func in (50, "monthly calendar"):
        monthly_calendar()
    elif func in (51, "yearly calendar"):
        yearly_calendar()
    elif func in (52, "todo manager"):
        todo_manager()
    elif func in (53, "note manager"):
        note_manager()
    elif func in (54, "study timer"):
        study_timer()
    elif func in (55, "random item picker"):
        random_item_picker()
    elif func in (56, "remainder manager"):
        remainder_manager()
    elif func in (57, "password generator"):
        password_generator()
    elif func in (58, "random number generator"):
        random_number_generator()
    elif func in (59, "dice roller"):
        dice_roller()
    elif func in (60, "coin toss"):
        coin_toss()
    elif func in (61, "card shuffler"):
        card_shuffler()
    elif func in (62, "username generator"):
        username_generator()
    elif func in (63, "qr code generator"):
        qr_generator()
    elif func in (64, "password strength checker"):
        password_strength_checker()
    elif func in (65, "url validator"):
        url_validator()
    elif func in (66, "website checker"):
        website_checker()
    elif func in (67, "wikipedia search"):
        wikipedia_search()
    elif func in (68, "public ip finder"):
        public_ip_finder()
    elif func in (69, "url shortener"):
        url_shortener()
    elif func in (70, "internet speed test"):
        internet_speed_test()
    elif func in (71, "temperature convertor"):
        temperature_convertor()
    elif func in (72, "length convertor"):
        length_convertor()
    elif func in (73, "weight convertor"):
        weight_convertor()
    elif func in (74, "speed convertor"):
        speed_convertor()
    elif func in (75, "area calculator"):
        area_calculator()
    elif func in (76, "volume calculator"):
        volume_calculator()
    elif func in (77, "geometry calculator"):
        geometry_calculator()
    elif func in (78, "system information"):
        system_information()
    elif func in (79, "ram usage"):
        ram_usage()
    elif func in (80, "cpu information"):
        cpu_information()
    elif func in (81, "storage information"):
        storage_information()
    elif func in (82, "system uptime checker"):
        system_uptime()
    elif func in (83, "directory size"):
        directory_size()
    elif func in (84, "linear graph"):
        linear_graph()
    elif func in (85, "quadratic graph"):
        quadratic_graph()
    elif func in (86, "cubic graph"):
        cubic_graph()
    elif func in (87, "sine graph"):
        sine_graph()
    elif func in (88, "cosine graph"):
        cosine_graph()
    elif func in (89, "exponential graph"):
        exponential_graph()
    elif func in (90, "bar graph"):
        bar_graph()
    elif func in (91, "pie chart"):
        pie_chart()
    elif func in (92, "histogram"):
        histogram()
    elif func in (93, "scatter plot"):
        scatter_plot()
    elif func in (94, "box plot"):
        box_plot() 
    elif func in (95, "help"):
        help()
    elif func in (96, "exit"):
        print("Thank you for using Task Master!!")
        time.sleep(2)
        break