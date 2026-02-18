class Order:
        def __init__(self):
            self.item = []
            self.qty = []
            self.prices = []
            self.status = "Unpaid"

        def add_items(self, name , qty, price):
            self.item.append(name)
            self.qty.append(qty)
            self.prices.append(price)

        def total_price(self):
            Sum = 0
            for i in range (len(self.prices)):
                Sum += self.qty[i] * self.prices[i]
            return Sum

        def order_status(self):
            return self.status


class Payment:
        def pay_debit(self, order, otp):
            print("Processing debit payment")
            print(f"Verifying OTP: {otp}")
            order.status = "Paid"

        def pay_credit(self, order, otp):
            print("Processing credit payment")
            print(f"Verifying OTP: {otp}")
            order.status = "Paid"

order = Order()
order.add_items("Earphones", 1, 50)
order.add_items("Mouse", 2, 50)



total = order.total_price()
print("Total is:", total)
print("Order Status:",order.order_status())

payment = Payment()
payment.pay_debit(order, "1234")
print("--------")
payment.pay_credit(order, "5432")
print("Order Status:",order.order_status())