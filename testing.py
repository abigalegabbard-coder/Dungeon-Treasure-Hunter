class Locker: 
    def __init__(self): 
        """Initialize an empty locker.""" 
        self.is_locked = False 
        self.items = [] 
 
    def lock(self): 
        """Lock this locker.""" 
        self.is_locked = True 
 
a = Locker() 
b = Locker() 
a.lock() 
print(a.is_locked)  # True 
print(b.is_locked)  # False 

lockers = [Locker(), Locker(), Locker()] 
lockers[1].lock() 
for locker in lockers: 
    print(locker.is_locked)

grid = [[10, 20, 30], 
        [40, 50, 60]] 
print(grid[1][2])  # 60 

rows = [] 
for y in range(2): 
    row = [] 
    for x in range(3): 
        row.append(Locker()) 
    rows.append(row) 

rows = [[Locker() for x in range(3)] for y in range(2)] 

def is_valid(x, y, width, height): 
    """Return whether the coordinates are inside the grid.""" 
    return 0 <= x < width and 0 <= y < height 
 
for row in grid: 
    for value in row: 
        print(value, end=" ") 
    print() 