class Fan:
    def __init__(self, switch = None):

        if switch is None:
            self.switch = int(input("Switch : "))
        else:
            self.switch = switch
        
        
        