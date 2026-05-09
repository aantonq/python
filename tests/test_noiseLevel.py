import unittest
from project.measurement.noiseLevel.noiselevel import NoiseLevel
from project.location.location import Location
from project.colors.colors import color_status
''' Тести для класа NoiseLevel '''
class TestNoiseLevel(unittest.TestCase):
    def setUp(self):
        self.loc=Location("Kyiv",90,-180,"park")
        self.noise=NoiseLevel(50,self.loc)
        self.n2=NoiseLevel(70,self.loc)
        self.n3=NoiseLevel(90,self.loc)
        self.n4=NoiseLevel(130,self.loc)

#------------------------ тести методів ------------------------------

    def test_init(self):
        self.assertIsInstance(self.loc,Location)
        self.assertIsInstance(self.noise,NoiseLevel)
        self.assertEqual(self.noise.value, 50)
        self.assertEqual(self.noise.unit,"дБ")
        self.assertEqual(self.noise.location,self.loc)
        
    def test_quality_index(self):
        self.assertEqual(self.noise.quality_index(),300)
        self.assertEqual(self.n2.quality_index(),200)
        self.assertEqual(self.n3.quality_index(),100)
        self.assertEqual(self.n4.quality_index(),0)

    def  test_is_safe(self):
        self.assertEqual(self.noise.is_safe(),True)
        self.assertEqual(self.n2.is_safe(),False)
        self.assertEqual(self.n3.is_safe(),False)
        self.assertEqual(self.n4.is_safe(),False) 

    def test_noise_sources(self):
        self.assertEqual(self.noise.noise_sources(),"Гучна розмова")
        self.assertEqual(self.n2.noise_sources(),"Крики шумної компанії")
        self.assertEqual(self.n3.noise_sources(),"Концерт")
        self.assertEqual(self.n4.noise_sources(),"Двигун літака") 

#-------------- str and repr -------------------------------

    def test__str__(self):
        text=f"{self.noise.value} {self.noise.unit} (як {self.noise.noise_sources()}) ({self.noise.time}). Знаходиться в межах норми: {color_status(self.noise.is_safe())}"
        self.assertEqual(text,self.noise.__str__())
        text=f"{self.n4.value} {self.n4.unit} (як {self.n4.noise_sources()}) ({self.n4.time}). Знаходиться в межах норми: {color_status(self.n4.is_safe())}"
        self.assertEqual(text,self.n4.__str__())


    def test_repr(self):
        text=f"Measurement: ({self.n3.value})({self.n3.unit})" 
        self.assertEqual(text,self.n3.__repr__())

#------------------------- валідація -------------------------------------
    
    def test_invalid_loc(self):
        with self.assertRaises(TypeError):
            NoiseLevel(10,)

    def test_invalid_value(self):
        with self.assertRaises(ValueError):
            NoiseLevel(-10,self.loc)
        with self.assertRaises(TypeError):
            NoiseLevel("1",self.loc)

    def test_invalid_unit(self):
        with self.assertRaises(TypeError):
            NoiseLevel(10,"",self.loc)
        with self.assertRaises(TypeError):
            NoiseLevel(10,12,self.loc)



if __name__ == "__main__":
    unittest.main()