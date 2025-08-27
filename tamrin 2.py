# parham peyravi tamrin 2
import random
def lottery():
    num_numbers = int(input("How many phone numbers should be generated? "))
    num_winners = int(input("How many winners do you want? "))

    if num_winners > num_numbers:
        print("The number of winners cannot be more than the total phone numbers!")
        return

    phone_numbers = []
    pre = "09"
    for _ in range(num_numbers):
        numbers = random.randint(100_000_000, 999_999_999)
        phone_number = f'{pre}{numbers}'
        phone_numbers.append(phone_number)

    winners = random.sample(phone_numbers, num_winners)

    print("\n--- Winners ---")
    for i, winner in enumerate(winners, start=1):
        first_4_digits = winner[:4]
        last_3_numbers = winner[-3:]
        stars = '***'
        print(f"Winner {i}: {first_4_digits}{stars}{last_3_numbers}")

lottery()
