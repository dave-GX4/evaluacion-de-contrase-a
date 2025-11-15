from password.domain.entities.password import PasswordEvaluator
from password.domain.password_repository import PasswordRepository
from password.infrastructure.dependencias import CSV_LOADED_SUCCESSFULLY

class EvaluatePasswordUseCase:
    def __init__(self, password_repository: PasswordRepository):
        self.password_repository = password_repository

    def execute(self, password: str) -> dict:
        try:
            evaluator = PasswordEvaluator(password)

            entropy = evaluator.calculate_entropy()
            strength = evaluator.check_strength_by_entropy(entropy)
            crack_time = evaluator.calculate_crack_time(entropy)
            
            is_compromised, compromise_reason = self.password_repository.is_password_compromised(password)
            
            missing_chars = evaluator.get_missing_character_types()
            
            points = 0
            if "Fuerte" in strength: points += 40
            elif "Aceptable" in strength: points += 20
            elif "Débil" in strength: points += 10
            
            if not missing_chars: points += 20
            
            if is_compromised:
                points = max(0, points - 50)

            response = {
                "password_evaluated": True,
                "points": points,
                "error_password": missing_chars,
                "entropy": f"{entropy} bits",
                "strength_entropy": strength,
                "pass_compromised": compromise_reason,
                "crack_time": crack_time
            }

            if not CSV_LOADED_SUCCESSFULLY:
                response["warning_server"] = "La verificación de contraseñas comprometidas no está activa."
                response["pass_compromised"] = "Verificación no disponible."

            return response
            
        except ValueError as ve:
            return { "password_evaluated": False, "error_general": str(ve) }
        except Exception as e:
            return { "password_evaluated": False, "error_general": f"Ocurrió un error inesperado: {e}" }