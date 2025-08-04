import random

users = [
    "Valeria", "Antonia", "Samuel", "Santiago", "Nicolas", "Juan", "Esteban", "Lalinde"
]

def generate_transaction():
    sender, receiver = random.sample(users, 2)
    amount = round(random.uniform(10, 1000), 2)
    transaction = {
        "sender": sender,
        "receiver": receiver,
        "amount": amount
    }
    return transaction