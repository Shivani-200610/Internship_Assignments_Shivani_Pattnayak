

def buggy_add_item(item, cart=[]):
    cart.append(item)
    return cart


print("Part A - Bug Demonstration")

print(buggy_add_item("apple"))
print(buggy_add_item("banana"))
print(buggy_add_item("milk", cart=["bread"]))
print(buggy_add_item("eggs"))

print()

# Explanation:
# The default list cart=[] is created only once.
# Calls that do not provide a cart share the same list.
# Therefore apple, banana and eggs end up in the same list.




def add_item(item, cart=None):
    if cart is None:
        cart = []

    cart.append(item)
    return cart


print("Part B - Fixed Function")

print(add_item("apple"))
print(add_item("banana"))
print(add_item("milk", ["bread"]))
print(add_item("eggs"))

print()

# Each call without a cart now gets a fresh empty list.



def create_cart(owner, discount=0):
    return {
        "owner": owner,
        "items": [],
        "discount": discount
    }


def add_to_cart(cart, name, price, qty=1):
    item = {
        "name": name,
        "price": price,
        "qty": qty
    }

    cart["items"].append(item)


def update_price(price_tuple, new_price):
    # Tuples are immutable.
    # Attempting to change an element will raise TypeError.
    price_tuple[0] = new_price


def calculate_total(cart):
    total = 0

    for item in cart["items"]:
        total += item["price"] * item["qty"]

    discount_amount = total * cart["discount"] / 100
    final_total = total - discount_amount

    return final_total




cart1 = create_cart("Aarav", 10)
cart2 = create_cart("Diya", 5)

# Add items to first cart
add_to_cart(cart1, "Laptop", 50000, 1)
add_to_cart(cart1, "Mouse", 1000, 2)

# Add items to second cart
add_to_cart(cart2, "Book", 500, 3)
add_to_cart(cart2, "Pen", 20, 5)

print("Cart 1")
print(cart1)

print()

print("Cart 2")
print(cart2)

print()

print("Total for Cart 1:", calculate_total(cart1))
print("Total for Cart 2:", calculate_total(cart2))

print()



price_tuple = (100,)

try:
    update_price(price_tuple, 200)
except TypeError as e:
    print("Tuple Error:", e)

print()

# -----------------------------
# Discussion Points
# -----------------------------

# 1. Why is discount=0 safe but cart=[] dangerous?
#
# discount=0 is safe because integers are immutable.
# cart=[] is dangerous because lists are mutable and
# the same list object gets reused across function calls.

# 2. What is the difference between rebinding and mutating?
#
# Rebinding:
# x = [1, 2]
# x = [3, 4]
# x now refers to a new object.
#
# Mutating:
# x.append(5)
# The existing object is modified.

# 3. Which of these are mutable?
#
# Mutable:
# list, dict, set
#
# Immutable:
# tuple, str, int

# 4. When you pass a list into a function and modify it,
# do changes reflect outside? Why?
#
# Yes.
# Lists are mutable, and the function receives a reference
# to the same list object. Any modification affects the
# original list.