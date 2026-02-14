import random


class A:
    def __init__(self):
        # 1. Ask for input immediately when object is created
        self.mobile_number = input("Enter mobile number: ")

        # 2. Check validity
        if len(self.mobile_number) == 10:
            self.digit_input = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]
            # 3. Call the generation method automatically
            self.random_digit()
        else:
            print("Enter valid mobile number")

    def random_digit(self):
        # Pick 4 unique digits from our stored list
        digit_4 = random.sample(self.digit_input, 4)
        final = "".join(map(str, digit_4))
        print(f"Generated PIN: {final}")


# Just creating the object now runs everything
obj = A()



