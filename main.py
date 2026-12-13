class PaymentMethod:
    def pay(self, amount):
        raise NotImplementedError('Subclasses must implement this method')
    def validate_amount(self, amount):
        if amount <= 0:
            raise ValueError('Amount must be greater than zero.')

class CreditCard(PaymentMethod):
    def __init__(self, card_number):
        cleaned = str(card_number).replace(" ", "").replace("-", "")
        if not cleaned.isdigit() or len(cleaned) < 4:
            raise ValueError('Invalid credit card number.')
        self.card_number = cleaned
        
    def pay(self, amount):
        self.validate_amount(amount)
        return f'Paid ${amount} using Credit Card ending in {self.card_number[-4:]}'

class PayPal(PaymentMethod):
    def __init__(self, email):
        cleaned_email = str(email).strip()
        if '@' not in cleaned_email or '.' not in cleaned_email:
            raise ValueError('Email must have @ and .')
        self.email = cleaned_email

    def pay(self, amount):
        self.validate_amount(amount)
        return f"Paid ${amount} via PayPal account ({self.email})"
        

class Crypto(PaymentMethod):
    def __init__(self, wallet_address):
        wallet_address = str(wallet_address).strip()
        if len(wallet_address) < 6:
            raise ValueError('Wallet address must be at least 6 characters.')
        self.wallet_address = wallet_address

    def pay(self, amount):
        self.validate_amount(amount)
        return f"Paid ${amount} using Crypto wallet ({self.wallet_address[:6]}...)"
        
def process_payment(payment_method, amount):
    if not isinstance(payment_method, PaymentMethod):
        raise TypeError("Invalid payment method.")
    return payment_method.pay(amount)
    
if __name__ == "__main__":
    card = CreditCard("1234567812345678")
    paypal = PayPal("teo@gmail.com")
    crypto = Crypto("0x999888777")

    # Act & Assert
    assert process_payment(card, 100) == "Paid $100 using Credit Card ending in 5678"
    assert process_payment(paypal, 50) == "Paid $50 via PayPal account (teo@gmail.com)"
    assert process_payment(crypto, 200) == "Paid $200 using Crypto wallet (0x9998...)"
    print("Test 1 (Polymorphism payment) passed!")

    try:
        PaymentMethod().pay(100)
        assert False
    except NotImplementedError:
        print("Test 2 (Base class contract) passed!")

    try:
        process_payment(card, -50)
        assert False
    except ValueError:
        pass

    try:
        CreditCard("12")
        assert False
    except ValueError:
        pass

    try:
        process_payment("cash", 100)
        assert False
    except TypeError:
        print("Test 3 (Defensive validation) passed! All tests succeeded.")