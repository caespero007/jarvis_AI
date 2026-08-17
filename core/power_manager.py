import time


class PowerManager:

    def __init__(self):

        self.state = "sleep"

    def sleep(self):

        self.state = "sleep"

    def listening(self):

        self.state = "listening"

    def working(self):

        self.state = "working"

    def get_state(self):

        return self.state

    def idle(self):

        time.sleep(0.2)