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


class Payment(ABC):
    @abstractmethod
    def pay(self, order):
        pass

class TWOFA(ABC):
    @abstractmethod
    def auth_sms(self, code):
        pass


class DebitPayment(Payment,TWOFA):

    def __init__(self, otp):
        self.otp = otp
        self.verified = False

    def auth_sms(self, code):
        print(f"Verifying Sms Code: {code}")
        self.verified = True
        print(f"Verified?: {self.verified}")

    def pay(self, order):
        if not self.verified:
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

class EsewaPayment(Payment,TWOFA):

    def __init__(self, email):
        self.email = email
        self.verified = False

    def auth_sms(self, code):
        print(f"Verifying Sms Code: {code}")
        self.verified = True
        print(f"Verified?: {self.verified}")

    def pay(self, order):
        if not self.verified:
            raise Exception("Not Authorized")
        print("Processing ESEWA payment")
        print(f"Verifying Email: {self.email}")
        order.status = "Paid"

order = Order()
order.add_items("Earphones", 1, 50)
order.add_items("Mouse", 2, 50)

total = order.total_price()
print("Total is:", total)
print("Order Status:", order.order_status())

print("------------")
payment1 = DebitPayment("1234")
payment1.auth_sms("1234")
payment1.pay(order)
print("Order Status:", order.order_status())


print("------------")
payment2 = CreditPayment("5432")
payment2.pay(order)
print("Order Status:", order.order_status())

print("------------")
payment3 = EsewaPayment("abc@gmail.com")
payment3.auth_sms("4321")
payment3.pay(order)
print("Order Status:", order.order_status())




