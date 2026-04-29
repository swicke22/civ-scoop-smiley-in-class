import time
from smiley import Smiley
from blinkable import Blinkable

class Angry(Smiley, Blinkable):
    def __init__(self):
        super().__init__(complexion=Smiley.RED)

        self.draw_mouth()
        self.draw_eyes()
        self.blink()

    def draw_mouth(self):
        """
        Draws the mouth feature on a smiley
        """
        mouth = [41, 49, 34, 42, 35, 36, 44, 45, 53]
        for pixel in mouth:
            self.pixels[pixel] = self.BLANK

    def draw_eyes(self, wide_open=True):
        """
        Draws open or closed eyes on a smiley
        :param wide_open: Render eyes wide open or shut
        """
        eyes = [10, 13]
        for pixel in eyes:
            if wide_open:
                eyes = self.BLANK
            else:
                eyes = self.complexion
            self.pixels[pixel] = eyes

        eyes = [10, 13, 18, 21]
        for pixel in eyes:
            # ternary
            # Python: true_outcome if condition else false_outcome
            # Elsewhere: condition ? true_outcome : false_outcome
            self.pixels[pixel] = self.BLANK if wide_open else self.complexion


    def blink(self, delay=0.25):
        """
       Blinks the smiley's eyes once
        
        :param delay: Delay between blinks (in seconds)
        """
        self.draw_eyes(wide_open=False)
        self.show()
        time.sleep(delay)
        self.draw_eyes(wide_open=True)
        self.show()
