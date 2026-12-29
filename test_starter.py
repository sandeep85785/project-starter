import unittest
from starter import greet


class GreetingTests(unittest.TestCase):
    def test_named_greeting(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_world_greeting(self):
        self.assertEqual(greet("world"), "Hello, world!")
        
