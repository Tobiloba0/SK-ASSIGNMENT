class Television:

    def __init__(self):
        self.channel = 0
        self.volume = 0
        self.power = False

    def turn_on(self)->None:
        self.power = True

    def turn_off(self)->None:
        self.power = False
        self.volume = 0
        self.channel = 0

    def increase_volume(self)->None:
        if self.power:
            if self.volume <= 30:
                self.volume = self.volume + 1
            else:
                raise ValueError("Volume cannot be more than 30.")
        else:
            raise ValueError("The Television needs to be turn on first")

    def decrease_volume(self)->None:
        if self.power:
            if self.volume > 0:
                self.volume = self.volume - 1

    def set_channel(self, channel:int)->None:
        if self.power:
            self.channel = channel

    def next_channel(self):
        if self.power:
            if self.channel <= 20:
                self.channel = self.channel + 1
            else:
                raise ValueError("Channel cannot be greater than 20.")
        else:
            raise ValueError("The Television needs to be turn on first")


    def previous_channel(self):
        if self.power:
            if self.channel > 0:
                self.channel = self.channel - 1
            else:
                raise ValueError("Channel is at the last channel.")
        else:
                raise ValueError("The Television needs to be turn on first")






