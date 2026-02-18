# SOLID Principles in Python

A practical implementation of SOLID principles using a payment processing system as an example.

## Overview

This repository shows all five SOLID principles through progressive iterations of an order and payment system. Each principle is implemented in a separate file, building upon the previous concepts.

## SOLID Principles

### 1. Single Responsibility Principle (SRP)

A class should have only one reason to change.

**Implementation:**
- `Order` class: Manages order items, quantities, and prices
- `Payment` class: Handles payment processing logic

By separating concerns, each class has a single, well-defined responsibility.

---

### 2. Open/Closed Principle (OCP)
Software entities should be open for extension but closed for modification.

**Implementation:**
- Created an abstract `Payment` class using ABC
- Extended functionality by adding new payment methods (`EsewaPayment`, `DebitPayment`, `CreditPayment`) without modifying existing code
- New payment methods can be added by simply creating new classes that inherit from `Payment`

---

### 3. Liskov Substitution Principle (LSP)
Objects of a superclass should be replaceable with objects of its subclasses without breaking the application.

**Implementation:**
- Modified payment methods to accept different authentication parameters
- `EsewaPayment` uses email verification instead of OTP
- All payment subclasses can still be used interchangeably through the `Payment` interface
- Each subclass maintains its own initialization requirements while respecting the `pay()` contract

---

### 4. Interface Segregation Principle (ISP)
Clients should not be forced to depend on interfaces they do not use.

**Implementation (Version 1):**
- Created separate `TWOFA` interface for 2-factor authentication
- Only payment methods requiring 2FA implement this interface
- `CreditPayment` doesn't need 2FA, so it only implements `Payment`

**Implementation (Version 2):**
- Improved design by creating an `SMS` authorizer class
- Payment methods that need authorization inject the authorizer
- Better separation of authentication logic from payment processing

---

### 5. Dependency Inversion Principle (DIP)
High-level modules should not depend on low-level modules. Both should depend on abstractions.

**Implementation:**
- Created abstract `Authorizer` interface
- Concrete authorizers (`SMS`, `Recaptcha`) implement the `Authorizer` interface
- Payment classes depend on the `Authorizer` abstraction, not concrete implementations
- Easy to swap authorization methods without modifying payment classes


## Running the Examples

Each file can be run independently to see the principle in action:

```bash
python SingleResponsibilityPrinciple.py
python OpenClosedPrinciple.py
python LiskovSubstitutionPrinciple.py
python InterfaceSegregationPrinciple.py
python InterfaceSegregationPrinciple2.py
python DependencyInversion.py
```

