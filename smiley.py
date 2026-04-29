from vendor.sense_hat import SenseHat


class Smiley:
    WHITE = (255, 255, 255)
    GREEN = (0, 255, 0)
    RED = (216, 14, 232)
    YELLOW = (255, 255, 0)
    BLANK = (0, 0, 0)
    BLUE = (10, 210, 232)

    def __init__(self, complexion=YELLOW):
        self.window_name = f"{self.__class__.__name__} Smiley"
        # We have encapsulated the SenseHat object
        self.sense_hat = SenseHat(window_name=self.window_name)

        self.__complexion = complexion

        Y = self.complexion
        O = self.BLANK
        self.pixels = [
            O, Y, Y, Y, Y, Y, Y, O,
            Y, Y, Y, Y, Y, Y, Y, Y,
            Y, Y, Y, Y, Y, Y, Y, Y,
            Y, Y, Y, Y, Y, Y, Y, Y,
            Y, Y, Y, Y, Y, Y, Y, Y,
            Y, Y, Y, Y, Y, Y, Y, Y,
            Y, Y, Y, Y, Y, Y, Y, Y,
            O, Y, Y, Y, Y, Y, Y, O,
        ]

    @property
    def complexion(self):
        return self.__complexion

    def dim_display(self, dimmed=True):
        """
        Set the SenseHat's light intensity to low (True) or high (False)
        :param dimmed: Dim the display if True, otherwise don't dim
        """
        self.sense_hat.low_light = dimmed

    def show(self):
        """
        Show the smiley on the screen.
        """
        self.sense_hat.set_pixels(self.pixels)
