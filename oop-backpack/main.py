# OOP BACKPACK ASSIGNMENT

class Backpack:
    def __init__(self, color, size, items, open):
        self.color = color
        self.size = size
        self.items = []
        self.open = False

    # Methods
    def open_bag(self):
        self.open = True
        print("Backpack is open.")
    
    def close_bag(self):
        self.open = False
        print("Backpack is closed.")

    def putin(self, item):
        if self.open == True:
            self.items.append(item)
            print(f"{item} added to backpack.")
        else:
            print("Backpack not open!")

    def takeout(self, item):
        if self.open == True and item in self.items:
            self.items.remove(item)
            print(f"{item} removed from the backpack.")

# Define small blue backpack
small_blue = Backpack("Blue", "Small", "", False)

# Define medium red backpack
medium_red = Backpack("Red", "Medium", "", False)

# Define large green backpack
large_green = Backpack("Green", "Large", "", False)

# Run Task 3 with small blue backpack
small_blue.open_bag()
small_blue.putin("Lunch")
small_blue.putin("Jacket")
small_blue.close_bag()
small_blue.open_bag()
small_blue.takeout("Jacket")
small_blue.close_bag()

# Print out the items in the backpack
for n in range(len(small_blue.items)):
    print({f"{n + 1}: {small_blue.items[n]}"})