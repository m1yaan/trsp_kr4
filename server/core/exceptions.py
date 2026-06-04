class CustomExceptionA(Exception):
    status_code = 400
    default_message = "Некорректный запрос"

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message
        super().__init__(self.message)


class CustomExceptionB(Exception):
    status_code = 404
    default_message = "Объект не найден"

    def __init__(self, message: str | None = None):
        self.message = message or self.default_message
        super().__init__(self.message)
