import math
import re

class PasswordEvaluator:
    def __init__(self, password: str):
        if not password or not isinstance(password, str):
            raise ValueError("La contraseña no puede estar vacía y debe ser un texto.")
        self.password = password
        self.length = self._calculate_L()

    def _calculate_L(self) -> int:
        return len(self.password)

    def _calculate_N(self) -> int:
        n = 0
        if re.search(r"[a-z]", self.password):
            n += 26
        if re.search(r"[A-Z]", self.password):
            n += 26
        if re.search(r"[0-9]", self.password):
            n += 10
        if re.search(r"[^a-zA-Z0-9]", self.password):
            n += 32 
        return n

    def calculate_entropy(self) -> float:
        n_space = self._calculate_N()
        if n_space == 0:
            return 0.0
        entropy = self.length * math.log2(n_space)
        return round(entropy, 2)

    def check_strength_by_entropy(self, entropy: float) -> str:
        if entropy < 40:
            return "Muy Débil"
        elif entropy < 60:
            return "Débil"
        elif entropy < 80:
            return "Aceptable"
        else:
            return "Fuerte"

    def calculate_crack_time(self, entropy: float) -> str:
        attack_rate_per_second = 10**11
        combinations = 2**entropy
        seconds_to_crack = combinations / attack_rate_per_second

        if seconds_to_crack < 60:
            return f"{seconds_to_crack:.2f} segundos"
        elif seconds_to_crack < 3600:
            return f"{seconds_to_crack/60:.2f} minutos"
        elif seconds_to_crack < 86400:
            return f"{seconds_to_crack/3600:.2f} horas"
        elif seconds_to_crack < 31536000:
            return f"{seconds_to_crack/86400:.2f} días"
        else:
            return f"{seconds_to_crack/31536000:.2f} años"

    def get_missing_character_types(self) -> list[str]:
        errors = []
        if not re.search(r"[a-z]", self.password):
            errors.append("Faltan letras minúsculas.")
        if not re.search(r"[A-Z]", self.password):
            errors.append("Faltan letras mayúsculas.")
        if not re.search(r"[0-9]", self.password):
            errors.append("Faltan números.")
        if not re.search(r"[^a-zA-Z0-9]", self.password):
            errors.append("Faltan símbolos.")
        return errors