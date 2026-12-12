from pydantic import BaseModel

class User(BaseModel):
    name: str
    age: int
    email: str

user = User(
    name="Kanif",
    age="ten",
    email="abc@gmail.com"
)

print(user)