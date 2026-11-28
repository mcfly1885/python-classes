import random

class Dice:

    #set faces value
    def setFaces(self, faces: int):
        if not isinstance(faces, int) or isinstance(faces, bool):
            raise TypeError("faces attribute must be int")
        if faces < 1:
            raise ValueError("faces attribute has negative value")
        self._faces = faces

    #get faces value
    def getFaces(self) -> int:
        return self._faces

    #roll the dice
    def roll(self) -> int:
        return random.randint(1,self._faces)