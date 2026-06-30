from typing import Any

from django.contrib.auth import get_user_model

from apps.accounts.repositories import UserRepository
from apps.core.exceptions import ServiceError

User = get_user_model()


class AuthService:
    def __init__(self) -> None:
        self.user_repo = UserRepository()

    def register(self, validated_data: dict[str, Any]) -> User:
        username = validated_data["username"]
        email = validated_data["email"]

        if self.user_repo.username_exists(username):
            raise ServiceError("Username already taken")

        if self.user_repo.email_exists(email):
            raise ServiceError("Email already registered")

        user = self.user_repo.create(
            username=username,
            email=email,
            first_name=validated_data.get("first_name", ""),
            last_name=validated_data.get("last_name", ""),
            phone_number=validated_data.get("phone_number", ""),
        )
        user.set_password(validated_data["password"])
        user.save()
        return user

    def get_profile(self, user: User) -> User:
        return user

    def update_profile(self, user: User, validated_data: dict[str, Any]) -> User:
        password = validated_data.pop("password", None)
        for field, value in validated_data.items():
            setattr(user, field, value)
        if password:
            user.set_password(password)
        user.save()
        return user
