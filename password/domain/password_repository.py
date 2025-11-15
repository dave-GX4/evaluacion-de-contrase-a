from abc import ABC, abstractmethod

class PasswordRepository(ABC):
    @abstractmethod
    def is_password_compromised(self, password: str) -> bool:
        pass