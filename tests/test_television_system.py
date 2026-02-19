import unittest
from television_system.television import Television

class MyTestCase(unittest.TestCase):

    def setUp(self):
        self.my_tv = Television()

    def test_object_exist(self):
        self.assertEqual(False, self.my_tv.power)

    def test_that_volume_is_zero_after_creation(self):
        self.assertEqual(0, self.my_tv.volume)

    def test_the_volume_increases_by_1(self):
        self.my_tv.turn_on()
        self.my_tv.increase_volume()
        self.assertEqual(1, self.my_tv.volume)

    def test_the_volume_can_be_increased_twice(self):
        self.my_tv.turn_on()
        self.my_tv.increase_volume()
        self.my_tv.increase_volume()
        self.assertEqual(2, self.my_tv.volume)

    def test_that_volume_is_increased_by_20(self):
        self.my_tv.turn_on()
        for count in range(20):
            self.my_tv.increase_volume()
        self.assertEqual(20, self.my_tv.volume)

    def test_that_volume_is_increased_by_20_then_reduced_by_10(self):
        self.my_tv.turn_on()
        for count in range(20):
            self.my_tv.increase_volume()
        for count in range(10):
            self.my_tv.decrease_volume()
        self.assertEqual(10, self.my_tv.volume)

    def test_that_channel_can_be_set(self):
        self.my_tv.turn_on()
        self.my_tv.set_channel(5)
        self.assertEqual(5, self.my_tv.channel)

    def test_that_next_channel_moves_to_the_next_channel(self):
        self.my_tv.turn_on()
        self.my_tv.next_channel()
        self.assertEqual(1, self.my_tv.channel)

    def test_that_previous_channel_takes_you_to_the_previous_channel(self):
        self.my_tv.turn_on()
        self.my_tv.set_channel(5)
        self.my_tv.previous_channel()
        self.assertEqual(4, self.my_tv.channel)

    def test_that_channel_cannot_be_increased_when_power_is_off(self):
        self.assertEqual(False, self.my_tv.channel)
        with self.assertRaises(ValueError):
            self.my_tv.next_channel()

    def test_that_volume_cannot_be_increased_when_tv_is_off(self):
        with self.assertRaises(ValueError):
            self.my_tv.increase_volume()

    def test_that_channel_can_get_to_20(self):
        self.my_tv.turn_on()
        for count in range(20):
            self.my_tv.next_channel()
        self.assertEqual(20, self.my_tv.channel)

    def test_that_channel_cannot_be_more_than_20(self):
        self.my_tv.turn_on()
        with self.assertRaises(ValueError):
            for count in range(25):
                self.my_tv.next_channel()


if __name__ == '__main__':
    unittest.main()
