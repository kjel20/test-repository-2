import pytest
from enforcing_invariants import Rectangle

rect = Rectangle()

def test_area_height_5_width_2():
    if rect.set_height(5.0) and rect.set_width(2.0):
        assert rect.get_area() == 10.0

def test_perimeter_height_5_width_2():
    if rect.set_height(5.0) and rect.set_width(2.0):
        assert rect.get_perimeter() == 14.0

def test_perimeter_0_5():
    if rect.set_height(0.0) and rect.set_width(5.0):
        assert rect.get_perimeter() == 10.0