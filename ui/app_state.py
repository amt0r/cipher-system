class AppState:
    def __init__(self):
        self.current_path: str | None = None
        self.binary_data: bytes | None = None

    @property
    def is_binary(self) -> bool:
        return self.binary_data is not None
