import unittest
from project.location.location import Location
''' Тести для класа Location '''
class TestLocation(unittest.TestCase):
    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")

#-------------------------- тести методів -----------------------------------

    def test_init(self):
        self.assertIsInstance(self.loc,Location)
        self.assertEqual(self.loc.name,"Kyiv") 
        self.assertEqual(self.loc.x,90)
        self.assertEqual(self.loc.y,-180)
        self.assertEqual(self.loc.type,"park")

#--------------------------- str and repr -----------------------------

    def test_str(self):
        str=f"{self.loc.name} ({self.loc.x} , {self.loc.y}) {self.loc.type}"
        self.assertEqual(str,self.loc.__str__())

    def test_repr(self):
        repr=f"Location :({self.loc.name}) (({self.loc.x} , {self.loc.y})) ({self.loc.type})"
        self.assertEqual(repr,self.loc.__repr__())

#----------------------------- валідація -----------------------------

    def test_invalid_x(self): 
        with self.assertRaises(ValueError):
            Location("Kyiv", "90", -180, "park")
        with self.assertRaises(ValueError):
            Location("Kyiv",21230, -180, "park")

    def test_invalid_y(self):
        with self.assertRaises(ValueError):
            Location("Kyiv", 90, -200, "park")
        with self.assertRaises(ValueError):
            Location("Kyiv", 90, "0", "park")

    def test_invalid_type(self):
        with self.assertRaises(TypeError):
            Location("Kyiv", 50, 30, 123)
        with self.assertRaises(TypeError): 
            Location("Kyiv", 50, 30,)

    def test_invalid_name(self):
        with self.assertRaises(TypeError):
            Location(45, 50, 30, "park")
        with self.assertRaises(TypeError):
            Location(50, 30,"park")





if __name__ == "__main__":
    unittest.main()
