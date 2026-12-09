import re

class Validator :
    @staticmethod
    def name_validator(name):
        if not isinstance(name, str) or not re.match(r"^[a-zA-Z]{2,30}$", name):
            raise ValueError("Invalid Name!")