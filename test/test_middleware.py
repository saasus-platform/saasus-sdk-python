from unittest import TestCase
from unittest.mock import patch

from saasus_sdk_python.middleware import middleware
from saasus_sdk_python.middleware.middleware import Authenticate
from saasus_sdk_python.src.auth import exceptions


class AuthenticateErrorTest(TestCase):
    def test_api_errors_return_unexpected_error(self):
        for error in (
            exceptions.UnauthorizedException(status=401, reason="Unauthorized"),
            exceptions.ServiceException(status=500, reason="Internal Server Error"),
        ):
            with patch.object(Authenticate, "user_info", side_effect=error):
                user_info, response = Authenticate().authenticate("test-token")

            self.assertIsNone(user_info)
            self.assertEqual(
                (response.data, response.message, response.type), ("N/A", str(error), "UnexpectedError")
            )

    def test_exceptions_are_importable_from_middleware(self):
        self.assertIs(middleware.UnauthorizedException, exceptions.UnauthorizedException)
        self.assertIs(middleware.ServiceException, exceptions.ServiceException)
