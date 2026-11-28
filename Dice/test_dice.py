import pytest
from Dice import Dice

@pytest.fixture
def dice():
    return Dice()

@pytest.mark.parametrize(
    "wrongFaces",
    ["6",True,6.2,(6,2),["6",6]]
)

#check if setFaces method raises TypeError error with ad non-int type
def test_setFacesWrongType(dice,wrongFaces):
     with pytest.raises(TypeError):
         dice.setFaces(wrongFaces)

#check if setFaces method raises ValueError when input is less than 1.
def test_setFacesNegativeValue(dice):
     with pytest.raises(ValueError):
         dice.setFaces(-6)

#check if getFaces return the set value
def test_getFaces(dice):
    dice.setFaces(6)
    assert dice.getFaces() == 6

#check if getFaces return an int
def test_getFacesType(dice):
    dice.setFaces(6)
    assert isinstance(dice.getFaces(), int)


#check if the result is between 1 and input range (faces number)
def test_roll(dice):
    dice.setFaces(6)
    result = dice.roll()
    assert 1 <= result <= dice.getFaces()

#check if the roll method return an int
def test_rollInt(dice):
    dice.setFaces(6)
    assert isinstance(dice.roll(), int)
