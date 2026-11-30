# Dice Class

## Description

Class that define the object "Dice". The dice can be rolled and generate an int number between 1 and the set number.

The class uses getter and setter method only, no constructor is define.

## Import

```python
from Dice import Dice
```

## Initialization

```python
dice = Dice()
```

## Attributes

| Attribute| Type | Description|
|---------|-------|----------|
| faces   | int   |defines the number of dice faces|

## Methods
- setFaces(faces): set the dice faces value (int)
- getFaces(): return the dice faces value (int)
- roll(): roll the dice and return the result (int)

# Usage Example
```python
from Dice import Dice

dice = Dice()

dice.setFaces(20)

faces = dice.getFaces()

result = dice.roll()

print("Dice faces: "+ str(faces))

print("Roll result: " + str(result))

```
## Tests

The class was tested with [pytest](test_dice.py).


[Back to Home Page](/README.md)

