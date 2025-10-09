def get_full_name(first_name: str, last_name: str):
    full_name = first_name.title() + " " + last_name.title()
    return full_name

def get_name_with_age(name: str, age: int):
    name_with_age = name + " is this old: " + str(age)
    return name_with_age

def get_items(item_a: str, item_b: int, item_c: float, item_d: bool, item_e: bytes): # type in python
    return item_a, item_b, item_c, item_d, item_d, item_e

def process_items(items: list[str]):
    for item in items:
        print(item)

# tuple is an immutable list in python
def process_items_1(items_t: tuple[int, int, str], items_s: set[bytes]):
    return items_t, items_s

# dict like map in java
def process_items_2(prices: dict[str, float]):
    for item_name, item_price in prices.items():
        print(item_name)
        print(item_price)

#union
def process_items_3(item: int | str):
    print(item)

#optional in python 10+
def say_hi(name: str | None = None):
    if name is not None:
        print(f"Hey {name}")
    else:
        print("Hello World")

say_hi()
print(get_full_name("john", "doe"))


class Person:
    def __init__(self, name: str):
        self.name = name

def get_person_name(one_person: Person):
    return one_person.name