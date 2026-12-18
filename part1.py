class Space:
    def __init__(self):
        """Initalizes the instance variables"""
        self.is_wall = False
        self.objects = []

    def get_symbol(self):
        """Returns a symbol depending if the space is a wall or not"""
        if self.is_wall:
            return "#"
        else:
            return "."

class Dungeon(Space):
    def __init__(self, width, height):
        """Stores dimensions and builds the grid""" #Assume positive integer dimensions
        self.width = width
        self.height = height

        #makes the grid
        self.grid = []
        for row in range(self.height):
            self.grid.append([])
            for col in range(self.width):
                self.grid[row].append(Space())

    def is_valid_position(self, x, y):
        """Returns True is the coordinates are inside the grid"""
        return 0 <= x < self.width and 0 <= y < self.height

    def get_space(self, x, y):
        """Returns the Space at the coordinates, None if invalid"""
        if self.is_valid_position(x, y):
            #needs to return a readable result; either a "#" or "."
            print(self.grid[y][x].get_symbol())
        else:
            return None

    def set_wall(self, x, y):
        """Set True for a valid space, False if invalid"""
        if self.is_valid_position(x, y):
            self.grid[y][x].is_wall = True
            return True
        else:
            return False

    def display(self):
        """Prints each row using each Space object's get_symbol method"""
        for row in self.grid:
            for space in row:
                print(space.get_symbol(), end=" ")
            print()


def main():
    """Gathers everything together"""
    value1 = Dungeon(10, 10)

    for val in range(0, 10):
        value1.set_wall(0, val) #sets the top and bottom rows as walls
        value1.set_wall(9, val)
        value1.set_wall(val, 0) #sets the side columns as walls
        value1.set_wall(val, 9)

    value1.set_wall(2, 2)
    value1.set_wall(3, 2)
    value1.set_wall(5, 3)
    value1.set_wall(5, 4)
    value1.set_wall(3, 6)
    value1.set_wall(4, 6)

    value1.display()

    #value1.get_space(0,0) #returns '#'
    #value1.get_space(-1,0) #returns none
    #value1.set_wall(0, 10) #returns False

if __name__ == "__main__":
    main()