import unittest
from unittest.mock import patch
from sideloop.server import App


class AppleAccountTests(unittest.TestCase):
    def test_email_and_phone(self):
        for value in ('person@example.com', '+15551234567', '5551234567'):
            with self.subTest(value=value), patch('sideloop.server.config.update') as update:
                App.apple_id(None, {'apple_id': value, 'password': 'test-only'})
                self.assertEqual(update.call_args.args[0]['APPLE_ID'], value)

    def test_bad_identifiers(self):
        for value in ('', 'not-an-account', 'hello@'):
            with self.subTest(value=value), self.assertRaises(ValueError):
                App.apple_id(None, {'apple_id': value, 'password': 'test-only'})


if __name__ == '__main__':
    unittest.main()
