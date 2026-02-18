#NOt all payment support 2FA so make a subclass

from abc import ABC, abstractmethod

class Order:
    def __init__(self):
        self.item = []
        self.qty = []
        self.prices = []
        self.status = "Unpaid"

    def add_items(self, name, qty, price):
        self.item.append(name)
        self.qty.append(qty)
        self.prices.append(price)

    def total_price(self):
        Sum = 0
        for i in range(len(self.prices)):
            Sum += self.qty[i] * self.prices[i]
        return Sum

    def order_status(self):
        return self.status

class Authorizer(ABC):
    @abstractmethod
    def is_authorized(self) -> bool:
        pass

class SMS(Authorizer):

    def __init__(self):
        self.authorized = False

    def verify_code(self, code):
        print(f"Verifying SMS Code: {code}")
        self.authorized = True

    def is_authorized(self) -> bool:
        return self.authorized

class Recaptcha(Authorizer):

    def __init__(self):
        self.authorized = False

    def not_a_robot(self):
        print("Not a robot")
        self.authorized = True

    def is_authorized(self) -> bool:
        return self.authorized

class Payment(ABC):
    @abstractmethod
    def pay(self, order):
        pass

class DebitPayment(Payment):

    def __init__(self, otp, authorizer: Authorizer):
        self.authorizer = authorizer
        self.otp = otp

    def pay(self, order):
        if not self.authorizer.is_authorized():
            raise Exception("Not Authorized")
        print("Processing Debit payment")
        print(f"Verifying OTP: {self.otp}")
        order.status = "Paid"

class CreditPayment(Payment):

    def __init__(self, otp):
        self.otp = otp

    def pay(self, order):
        print("Processing Credit payment")
        print(f"Verifying OTP: {self.otp}")
        order.status = "Paid"

class EsewaPayment(Payment):

    def __init__(self, email, authorizer: Authorizer):
        self.authorizer = authorizer
        self.email = email

    def pay(self, order):
        if not self.authorizer.is_authorized():
            raise Exception("Not Authorized")
        print("Processing Esewa payment")
        print(f"Verifying email: {self.email}")
        order.status = "Paid"

order = Order()
order.add_items("Earphones", 1, 50)
order.add_items("Mouse", 2, 50)

total = order.total_price()
print("Total is:", total)
print("Order Status:", order.order_status())

authorizer = SMS()
authorizer2 = Recaptcha()

print("------------")
payment1 = DebitPayment("1234",authorizer2)
authorizer.verify_code("1234")
authorizer2.not_a_robot()
payment1.pay(order)
print("Order Status:", order.order_status())


print("------------")
payment2 = CreditPayment("5432")
payment2.pay(order)
print("Order Status:", order.order_status())

print("------------")
payment3 = EsewaPayment("abc@gmail.com",authorizer)
authorizer.verify_code("abc@gmail.com")
payment3.pay(order)
print("Order Status:", order.order_status())




