# plp-python-week-five
# OOP Assignment: Classes, Inheritance & Polymorphism 🏗️🎭

## Description

This assignment demonstrates the use of **Object-Oriented Programming (OOP)** concepts in Python, including:

- **Classes & Objects**
- **Constructors**
- **Attributes & Methods**
- **Inheritance**
- **Polymorphism**
- **Encapsulation** (optional)

---

## Assignment 1: Design Your Own Class

We created a **Smartphone** class with the following features:

### Classes:
- `Smartphone` – Base class representing a generic smartphone
- `GamingPhone` – Subclass extending `Smartphone` with gaming-specific features

### Features:
- Initialize objects with **unique attributes** like brand, model, storage, battery, and GPU.
- Methods to simulate **making calls**, **taking photos**, and **playing games**.

**Example Usage:**
```python
phone1 = Smartphone("Apple", "iPhone 15", 256, 3500)
phone2 = GamingPhone("Asus", "ROG Phone 7", 512, 6000, "Adreno 730")

phone1.make_call("123-456-7890")
phone2.play_game("Genshin Impact")
