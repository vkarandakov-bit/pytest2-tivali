"""
Тесты для эндпоинта POST /api/Auth/signup.
"""

import pytest


class TestAuthSignup:
    """Класс для тестов, связанных с с регистрацией (POST /api/Auth/signup)"""

    def test_new_account_created(self, api_session, base_url, fake):
        """Тест операции создания нового аккаунта(POST) на эндпоинте /api/Auth/signup"""

        email = fake.unique.email()
        payload = {"email": email}

        response = api_session.post(
            f"{base_url}/api/Auth/signup", json=payload, timeout=10
        )
        assert (
            response.status_code == 200
        ), f"Ожидался статус 200, но получен {response.status_code}. Ответ: {response.text}"
        response_data = response.json()
        assert isinstance(
            response_data, dict
        ), "Ответ должен быть JSON-объектом"
        assert (
            "email" in response_data
        ), f"В ответе отсутствует поле 'email'. Ответ: {response_data}"
        assert (
            "lang" in response_data
        ), f"В ответе отсутствует поле 'lang'. Ответ: {response_data}"
        assert (
            "token" in response_data
        ), f"В ответе отсутствует поле 'token'. Ответ: {response_data}"
        assert isinstance(
            response_data["token"], str
        ), "Token должен быть строкой"
        assert isinstance(
            response_data["lang"], str
        ), "Lang должен быть строкой"
        assert isinstance(
            response_data["email"], str
        ), "Email должен быть строкой"
        assert (
            response_data["email"] == email
        ), f"Email в ответе {response_data['email']} не совпадает с отправленным {email}"
        assert len(response_data["token"]) > 0, "Поле 'token' пустое"

    def test_signup_existing_email(self, api_session, base_url, fake):
        """
        Тест регистрация с уже существующим email.
        API возвращает 429 с сообщением
        "A password reset email has already been sent.
        Please check your email (including spam folder)."
        """
        email = fake.unique.email()
        payload = {"email": email}

        first_response = api_session.post(
            f"{base_url}/api/Auth/signup", json=payload, timeout=10
        )

        assert first_response.status_code == 200, (
            f"Для теста первая регистрация должна быть успешной (200), "
            f"но получен {first_response.status_code}. Ответ: {first_response.text}"
        )

        second_response = api_session.post(
            f"{base_url}/api/Auth/signup", json=payload, timeout=10
        )
        assert second_response.status_code == 429, (
            f"При повторной регистрации ожидался 429, "
            f"но получен {second_response.status_code}. Ответ: {second_response.text}"
        )
        response_data = second_response.json()
        assert (
            "error" in response_data
        ), f"В ответе должно быть поле 'error'. Ответ: {response_data}"
        assert (
            response_data["error"]["code"] == "user.signup.resetTokenSent"
        ), (
            f"Ожидался код ошибки 'user.signup.resetTokenSent', "
            f"но получен {response_data['error']['code']}"
        )
        assert (
            "values" in response_data["error"]
        ), f"В объекте error должно быть поле 'values'. Ответ: {response_data}"
        assert response_data["error"]["values"]["email"] == email, (
            f"Email в ответе ({response_data['error']['values']['email']}) "
            f"не совпадает с отправленным ({email})"
        )

    # параметризация для проверки граничных значений и негативных сценариев
    @pytest.mark.parametrize(
        "payload, expected_code, expected_message, expected_values, description",
        [
            (
                {},
                "user.email.notNull",
                "Email cannot be null.",
                "validation failed",
                "Пустое тело запроса",
            ),
            (
                {"email": "invalid.email"},
                "user.email.isInvalid",
                "Invalid email format",
                "invalid.email",
                "Невалидный формат email",
            ),
            (
                {"email": ""},
                "user.email.isRequired",
                "Email is required.",
                "",
                "Пустая строка в поле email",
            ),
        ],
        ids=["empty_body", "invalid_format", "empty_string"],
    )
    def test_signup_validation_errors(
        self,
        api_session,
        base_url,
        payload,
        expected_code,
        expected_message,
        expected_values,
        description,
    ):
        """
        Проверка валидации поля email на пустое тело,
        невалидный формат, пустую строку, параметризация выше
        """
        response = api_session.post(
            f"{base_url}/api/Auth/signup", json=payload, timeout=10
        )

        assert response.status_code == 409, (
            f"[{description}] Ожидался статус 409, "
            f"но получен {response.status_code}. Ответ: {response.text}"
        )

        response_data = response.json()
        assert (
            "error" in response_data
        ), f"[{description}] В ответе отсутствует объект 'error'"

        assert response_data["error"]["code"] == expected_code, (
            f"[{description}] Неверный код ошибки. Ожидался '{expected_code}', "
            f"получен '{response_data['error']['code']}'"
        )

        assert response_data["error"]["message"] == expected_message, (
            f"[{description}] Неверное сообщение. Ожидалось '{expected_message}', "
            f"получено '{response_data['error']['message']}'"
        )

        assert response_data["error"]["values"] == expected_values, (
            f"[{description}] Неверное значение в 'values'. Ожидалось '{expected_values}', "
            f"получено '{response_data['error']['values']}'"
        )
