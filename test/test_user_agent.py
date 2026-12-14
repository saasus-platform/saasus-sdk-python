from unittest import TestCase
from unittest.mock import patch

from saasus_sdk_python._user_agent import SDK_USER_AGENT, merge_headers
from saasus_sdk_python.client.auth_client import SignedAuthApiClient
from saasus_sdk_python.callback.callback import Callback
from saasus_sdk_python.middleware.middleware import Authenticate
from saasus_sdk_python.src.auth.api_client import ApiClient


class StopRequest(Exception):
    pass


class UserAgentTest(TestCase):
    def test_default_user_agent(self):
        self.assertEqual(merge_headers({}, None), {"User-Agent": SDK_USER_AGENT})

    def test_request_user_agent_takes_precedence_case_insensitively(self):
        defaults = {"User-Agent": "Default/1.0", "Accept": "application/json"}
        request = {"user-agent": "Example/1.0", "Authorization": "signature"}

        self.assertEqual(
            merge_headers(defaults, request),
            {
                "User-Agent": f"Example/1.0 {SDK_USER_AGENT}",
                "Accept": "application/json",
                "Authorization": "signature",
            },
        )

    def test_user_agent_is_not_duplicated(self):
        headers = {"User-Agent": f"Example/1.0 {SDK_USER_AGENT}"}
        self.assertEqual(merge_headers(headers, None), headers)

    def test_stale_sdk_identifiers_are_replaced(self):
        defaults = {"User-Agent": "SaaSus-SDK-python/0.0.1"}
        self.assertEqual(merge_headers(defaults, None), {"User-Agent": SDK_USER_AGENT})
        request = {"User-Agent": "SaaSus-SDK-python/0.0.1 Example/1.0 SaaSus-SDK-python/0.0.2"}
        self.assertEqual(
            merge_headers(defaults, request), {"User-Agent": f"Example/1.0 {SDK_USER_AGENT}"}
        )

    def test_preserves_nested_comments_and_escaped_parentheses(self):
        comment = r"(outer \)  (inner SaaSus-SDK-python/0.0.1) \( SaaSus-SDK-python/0.0.2)"
        headers = {"User-Agent": f"Example/1.0 SaaSus-SDK-python/0.0.3 {comment} {SDK_USER_AGENT}"}

        self.assertEqual(merge_headers(headers, None), {"User-Agent": f"Example/1.0 {comment} {SDK_USER_AGENT}"})

    def test_generated_client_has_no_sdk_identifier(self):
        self.assertNotIn("SaaSus-SDK-python/", ApiClient().user_agent)

    def test_signed_client_sends_sdk_identifier(self):
        client = SignedAuthApiClient()
        with patch.object(client.client, "generate_signature", return_value={}):
            with patch.object(ApiClient, "request", side_effect=StopRequest) as request:
                with self.assertRaises(StopRequest):
                    client.call_api("/auth-info", "GET")

        self.assertEqual(request.call_args.args[3]["User-Agent"], f"{ApiClient().user_agent} {SDK_USER_AGENT}")

    def test_signed_client_preserves_request_override(self):
        client = SignedAuthApiClient(header_name="USER-AGENT", header_value="Default/1.0")
        user_agent = "Example/1.0 (mentions SaaSus-SDK-python/0.0.1)"
        with patch.object(client.client, "generate_signature", return_value={}):
            with patch.object(ApiClient, "request", side_effect=StopRequest) as request:
                with self.assertRaises(StopRequest):
                    client.call_api("/auth-info", "GET", header_params={"User-Agent": user_agent})

        headers = request.call_args.args[3]
        self.assertEqual(headers["User-Agent"], f"{user_agent} {SDK_USER_AGENT}")
        self.assertNotIn("user-agent", headers)

    def test_authenticate_adds_sdk_identifier(self):
        client = Authenticate()
        with patch.object(client.client, "generate_signature", return_value={}):
            with patch.object(ApiClient, "request", side_effect=StopRequest) as request:
                with self.assertRaises(StopRequest):
                    client.user_info("test-token")

        self.assertEqual(request.call_args.kwargs["headers"]["User-Agent"], SDK_USER_AGENT)

    def test_callback_adds_sdk_identifier(self):
        callback = Callback()
        for call in (
            lambda: callback.get_auth_credentials("test-code"),
            lambda: callback.get_refresh_token_auth_credentials("test-refresh-token"),
        ):
            with patch.object(callback.client, "generate_signature", return_value={}):
                with patch.object(ApiClient, "request", side_effect=StopRequest) as request:
                    with self.assertRaises(StopRequest):
                        call()

            self.assertEqual(request.call_args.kwargs["headers"]["User-Agent"], SDK_USER_AGENT)
