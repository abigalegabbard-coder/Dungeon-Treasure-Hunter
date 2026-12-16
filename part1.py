class Space:
    def __init__(self, is_wall, objects):
        """Initalizes the instance variables"""
        self.is_wall = is_wall
        self.objects = objects

    def get_symbol():
        """Returns a symbol depending if the space is a wall or not (If not a wall, just return)"""
        pass

class Dungeon(Space):
    def __init__(self, width, height):
        """Stores dimensions and builds the grid""" #Assume positive integer dimentions
        self.width = width
        self.height = height
        

    def is_valid_position(self, x, y):
        """Returns true is the coordinates are inside the grid"""
        if x > self.width or y > self.height:
            return False
        else:
            return True

    def get_space(self, x, y):
        """Returns the Space at the coordinates, or None if invalid"""
        pass

    def set_wall(self, x, y):
        """Set to True if it is a valid space, returns True on success or False if invalid"""
        pass

    def display(self):
        """Prints each row by using each Space object's get_symbol"""


def main():
    """Everything together"""
    pass

if __name__ == "__main__":
    main()