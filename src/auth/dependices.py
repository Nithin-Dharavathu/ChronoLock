from fastapi import Request
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from src.auth.utils import decode_token_jwt


class BearerToken(HTTPBearer):

    def __init__(self, auto_error: bool = True):
        super().__init__(auto_error=auto_error)

    async def __call__(
        self, request: Request
    ) -> HTTPAuthorizationCredentials | None:

        credentials = await super().__call__(request)

        if credentials is None:
            return None

        token = credentials.credentials

        token_data = decode_token_jwt(token)

        return credentials