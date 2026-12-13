# hidden setup for scene 5 (Pydantic schema + validating a simulated structured-output reply); no API key needed
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "assets", "_vendor"))  # pydantic vendored here (shared venv untouched)
from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int

reply = '{"name": "Ada", "age": 36}'
u = User.model_validate_json(reply)
print(u.name, u.age)
