#!/usr/bin/env python3
# Assignment: Bookstore OOP Lab - Book Class
# Description: Defines a Book object with validation and page turning capabilities.

class Book:
    def __init__(self, title, page_count):
        self.title = title
        # Call the setter method below to initialize and validate the page count
        self.page_count = page_count

    # This creates a getter property to read the page count value safely
    @property
    def page_count(self):
        return self._page_count

    # This creates a setter property that intercepts any attempt to change page_count
    @page_count.setter
    def page_count(self, value):
        if type(value) is int:
            self._page_count = value
        else:
            # Print the exact warning message that is required
            print("page_count must be an integer")

    def turn_page(self):
        # Print the exact text string required when a page is flipped
        print("Flipping the page...wow, you read fast!")
