"""Проверки исправленных ошибок."""

from unittest.mock import Mock, patch

import pytest
import requests

from ru.hse.Account import Account
from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse
from ru.hse.client.AccountManager import AccountManager
from ru.hse.client.ApiClient import ApiClient


@pytest.mark.parametrize("value", [0, 1, -1, 2**63 - 1, 0.0, -2.5, 100.25])
def test_numeric_response_round_trip(value):
    response = OperationResponse(0, value)
    restored = OperationResponse.from_string(response.to_result_string())
    assert restored.code == 0
    assert type(restored.body) is type(value)
    assert restored.body == value


def test_zero_session_can_register_and_logout():
    auth = Mock(spec=IAuthorizationSource)
    auth.register.return_value = OperationResponse(0, 0)
    auth.logout.return_value = OperationResponse(0)
    manager = AccountManager(auth, Mock(spec=IAccountDataSource))
    account = manager.register("user", "example")
    assert isinstance(account, Account)
    assert account.active_session == 0
    assert manager.logout(account)
    auth.logout.assert_called_once_with("user", 0)


@pytest.mark.parametrize("session", [True, False, "1", None])
def test_invalid_session_type_is_rejected(session):
    auth = Mock(spec=IAuthorizationSource)
    auth.register.return_value = OperationResponse(0, session)
    manager = AccountManager(auth, Mock(spec=IAccountDataSource))
    assert manager.register("user", "example") is None
    assert manager.get_exceptions()[-1].response.code == 4


@pytest.mark.parametrize(
    "method", ["withdraw", "deposit", "get_balance", "register", "login", "logout"]
)
def test_http_requests_have_timeout_and_tls_verification(method):
    client = ApiClient("https://example.test")
    args = ("user", 1, 2.0) if method in ("withdraw", "deposit") else ("user", 1)
    with patch("ru.hse.client.ApiClient.requests.post") as post:
        post.return_value.text = "0"
        assert getattr(client, method)(*args).code == 0
        assert post.call_args.kwargs["timeout"] == 10
        assert post.call_args.kwargs.get("verify", True) is True


def test_connection_error_is_reported():
    with patch(
        "ru.hse.client.ApiClient.requests.post",
        side_effect=requests.ConnectionError("offline"),
    ):
        assert ApiClient("https://example.test").get_balance("user", 1).code == 11


@pytest.mark.parametrize("text", ["invalid", "0|9|unknown", "0|2|invalid", "0|2"])
def test_invalid_response_is_reported(text):
    assert OperationResponse.from_string(text).code == 5


def test_nested_response_and_string_representation():
    response = OperationResponse(4, OperationResponse(0, 1.5))
    restored = OperationResponse.from_string(response.to_result_string())
    assert restored.body.body == 1.5
    assert "SUCCEED" in str(restored)
