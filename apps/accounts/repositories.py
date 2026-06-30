from typing import Optional

from django.contrib.auth import get_user_model

from apps.core.repository import BaseRepository

User = get_user_model()


class UserRepository(BaseRepository[User]):
    model = User

    def get_by_username(self, username: str) -> Optional[User]:
        try:
            return self.get_queryset().get(username=username)
        except User.DoesNotExist:
            return None

    def get_by_email(self, email: str) -> Optional[User]:
        try:
            return self.get_queryset().get(email=email)
        except User.DoesNotExist:
            return None

    def username_exists(self, username: str) -> bool:
        return self.get_queryset().filter(username=username).exists()

    def email_exists(self, email: str) -> bool:
        return self.get_queryset().filter(email=email).exists()
