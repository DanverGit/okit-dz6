from typing import Optional

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse


class Account:
    def __init__(self, login):
        self.storage: "Optional[IAccountDataSource]" = None
        self.login = login
        self.active_session: Optional[int] = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self):
        return self.active_session

    def withdraw(self, amount):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._validate_response(
            response,
            (
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.INCORRECT_SESSION,
                OperationResponse.NOT_LOGGED,
            ),
            (OperationResponse.SUCCEED, OperationResponse.NO_MONEY),
        )

    def deposit(self, amount):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._validate_response(
            response,
            (OperationResponse.CONNECTION_ERROR, OperationResponse.NOT_LOGGED),
        )

    def get_balance(self):
        if self.storage is None:
            return OperationResponse.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return OperationResponse.NOT_LOGGED_RESPONSE

        response = self.storage.get_balance(self.login, self.active_session)
        return self._validate_response(
            response,
            (
                OperationResponse.CONNECTION_ERROR,
                OperationResponse.NOT_LOGGED,
                OperationResponse.INCORRECT_SESSION,
            ),
        )

    @staticmethod
    def _validate_response(
        response: OperationResponse,
        empty_codes: tuple[int, ...],
        numeric_codes: tuple[int, ...] = (OperationResponse.SUCCEED,),
    ) -> OperationResponse:
        if response.code in empty_codes:
            return OperationResponse(response.code)
        if response.code == OperationResponse.UNDEFINED_ERROR:
            return response
        if response.code in numeric_codes and isinstance(response.body, float):
            return OperationResponse(response.code, response.body)
        return OperationResponse(OperationResponse.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data):
        self.storage = accounts_data
