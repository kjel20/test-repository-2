class Rectangle:
    def __init__(self, width=0, height=0):
        if width < 0 or height < 0:
            raise ValueError("Width and height must be positive numbers.")
        
        self._width = width
        self._height = height
    
    def set_width(self, width):
        if width < 0:
            raise ValueError("Width must be positive.")
        self._width = width

    def set_height(self, height):
        if height < 0:
            raise ValueError("Height must be positive.")
        self._height = height

    def get_area(self):
        area = self._height * self._width
        print(f"The area of the rectangle is {area}.")

    def get_perimeter(self):
        perimeter = 2 * (self._height + self._width)
        print(f"The perimeter of the rectangle is {perimeter}.")

    def is_square(self):
        if self._height == self._width:
            print("This is a square.")
        else:
            print("This is a rectangle.")

# MAIN 

rect = Rectangle()

try:
    rect.set_width(float(input("Enter width: ")))
    rect.set_height(float(input("Enter height: ")))
except ValueError as e:
    print(f"Error: {e}")
    exit()

rect.get_area()
rect.get_perimeter()
rect.is_square()
