# Assignment: Bookstore OOP Lab - Coffee Class
# Description: Defines a Coffee object with size restrictions and tipping functions.

class Coffee:
    def __init__(self, size, price):
        self.price = price
        # Call the setter method below to initialize and validate the size
        self.size = size

    # This creates a getter property to read the size value safely
    @property
    def size(self):
        return self._size

    # This creates a setter property that checks the size whenever it's updated
    @size.setter
    def size(self, value):
        if value in ["Small", "Medium", "Large"]:
            self._size = value
        else:
            # Print the exact warning message that is required
            print("size must be Small, Medium, or Large")

    def tip(self):
        # Print the exact message using the apostrophe (’) that is expected
        print("This coffee is great, here’s a tip!")
        # Increase the coffee's price attribute by 1
        self.price += 1
