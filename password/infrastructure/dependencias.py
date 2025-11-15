import pandas as pd
from functools import lru_cache
from password.domain.password_repository import PasswordRepository

CSV_LOADED_SUCCESSFULLY = False
COMPROMISED_PASSWORDS_SET = set()

@lru_cache(maxsize=None)
def load_and_clean_compromised_passwords(csv_path: str) -> set[str]:

    global CSV_LOADED_SUCCESSFULLY
    try:
        df = pd.read_csv(
            csv_path,
            header=0,
            usecols=['password'],
            on_bad_lines='skip',
            low_memory=False
        )
        passwords = df['password'].astype(str).str.strip().dropna()
        print(f"Éxito: Se cargaron {len(passwords)} contraseñas comprometidas.")
        CSV_LOADED_SUCCESSFULLY = True
        return set(passwords)
    except FileNotFoundError:
        print(f"ERROR CRÍTICO: El archivo de contraseñas comprometidas '{csv_path}' no fue encontrado.")
        CSV_LOADED_SUCCESSFULLY = False
        return set()
    except ValueError:
         print(f"ERROR CRÍTICO: El archivo '{csv_path}' no contiene la columna 'password'.")
         CSV_LOADED_SUCCESSFULLY = False
         return set()
    except Exception as e:
        print(f"ERROR CRÍTICO: Ocurrió un error inesperado al cargar '{csv_path}': {e}")
        CSV_LOADED_SUCCESSFULLY = False
        return set()

class AdvancedPasswordRepository(PasswordRepository):
    def __init__(self, compromised_passwords: set[str]):
        self._compromised_passwords = compromised_passwords
        self._substring_check_list = {p for p in self._compromised_passwords if len(p) >= 4}

    def is_password_compromised(self, password: str) -> (bool, str):
        if password in self._compromised_passwords:
            return (True, "Coincidencia exacta encontrada en una filtración de datos.")

        for pwned in self._substring_check_list:
            if pwned in password:
                return (True, f"La contraseña contiene una subcadena comprometida: '{pwned}'.")

        return (False, "La contraseña no parece estar comprometida.")

COMPROMISED_PASSWORDS_SET = load_and_clean_compromised_passwords('1millionPasswords.csv')
password_repository_instance = AdvancedPasswordRepository(COMPROMISED_PASSWORDS_SET)