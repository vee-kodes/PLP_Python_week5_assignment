# PLP_Python_week5_assignment

# Object-Oriented Programming

This exercise demonstrates key Object-Oriented Programming concepts in Python, including classes, inheritance, and polymorphism.

## Files Included

### 1. [book_class.py](book_class.py)
Implements a book class hierarchy demonstrating inheritance and polymorphism:
- **Book** (base class) with title, author, and genre attributes
- **Novel** (subclass) that overrides methods for fiction books
- **Atlas** (subclass) that overrides methods for reference books

### 2. [polymorphism_challenge.py](polymorphism_challenge.py)
Demonstrates polymorphism with vehicle classes:
- **Vehicle** (base class) with a `move()` method
- **Car** (subclass) that overrides `move()` with "Driving"
- **Plane** (subclass) that overrides `move()` with "Flying"

## How to Run

Execute each file separately:

```bash
python book_class.py
```
```bash
python polymorphism_challenge.py
```

# Concepts Demonstrated
- **Classes & Objects**: Creating custom classes with attributes and methods
- **Constructors**: Using `__init__()` to initialize objects with unique values
- **Inheritance**: Building class hierarchies with parent-child relationships
- **Polymorphism**: Implementing the same method differently across subclasses
- **Method Overriding**: Subclasses providing their own implementation of parent methods

## Learning Objectives Achieved

- ✅ Created custom classes with attributes and methods
- ✅ Used constructors to initialize objects with unique values  
- ✅ Implemented inheritance with base and subclasses
- ✅ Demonstrated polymorphism through method overriding
- ✅ Created multiple objects and tested their behavior

## Assignment Requirements Met

### Activity 1: Design Your Own Class!
- ✔️ Created `Book class` representing real-world entity
- ✔️ Added attributes (title, author, genre) and methods `(get_details, read)`
- ✔️ Used constructor to initialize objects with unique values
- ✔️ Added inheritance layer with Novel and Atlas subclasses

### Activity 2: Polymorphism Challenge!  
- ✔️ Created program with vehicles having same action `(move()`)
- ✔️ Each class defines `move()` differently `(Car → "Driving", Plane → "Flying")`
- ✔️ Demonstrated polymorphism through method overriding