# Polymorphic Payment Processing System (Python OOP)

A clean, extensible payment processing engine built in Python to demonstrate core **Object-Oriented Programming (OOP)** principles—specifically **Inheritance**, **Polymorphism**, and **Defensive Programming**.

---

## Key Concepts Demonstrated

* **Base Class Contract (`NotImplementedError`):** `PaymentMethod` acts as an interface/base class enforcing that every payment subclass implements its own `.pay()` behavior.
* **Inheritance & Code Reuse:** Subclasses (`CreditCard`, `PayPal`, `Crypto`) inherit shared validation logic (`validate_amount`) directly from `PaymentMethod` without duplicating code.
* **Polymorphism (`process_payment`):** A unified processor function handles any payment provider seamlessly through a single `.pay(amount)` interface, making it effortless to add new payment methods later.
* **Defensive Programming & Input Validation:**
  * Sanitizes and validates card numbers, email formats, and crypto wallet lengths during object instantiation (`__init__`).
  * Rejects non-positive transaction amounts (`ValueError`).
  * Guards `process_payment()` with `isinstance()` type checking (`TypeError`).
* **Automated Unit Testing:** Built-in test suite verifying happy paths, base class contracts, and edge-case error handling using `assert`.

---

## Architecture Overview

```text
PaymentMethod (Base Class)
├── validate_amount(amount)   # Shared validation (amount > 0)
├── pay(amount)               # Abstract contract -> raises NotImplementedError
│
├── CreditCard                # Masks card number (shows last 4 digits)
├── PayPal                    # Validates email structure (@ and .)
└── Crypto                    # Truncates wallet address (shows first 6 chars)
```

---

## Usage Example

```python
from payment_system import CreditCard, PayPal, Crypto, process_payment

# Initialize different payment methods
card = CreditCard("1234-5678-1234-5678")
paypal = PayPal("teo@gmail.com")
crypto = Crypto("0x999888777")

# Process payments through one polymorphic function
print(process_payment(card, 100))    # Paid $100 using Credit Card ending in 5678
print(process_payment(paypal, 50))   # Paid $50 via PayPal account (teo@gmail.com)
print(process_payment(crypto, 200))  # Paid $200 using Crypto wallet (0x9998...)
```

---

## Running the Tests

The project includes a self-contained unit test suite covering polymorphism, base class enforcement, and invalid input handling:

```bash
python payment_system.py
```

**Expected Output:**
```text
Test 1 (Polymorphism payment) passed!
Test 2 (Base class contract) passed!
Test 3 (Defensive validation) passed! All tests succeeded.
```

---

## Tech Stack

* **Language:** Python 3.x (Standard Library only — zero external dependencies)
