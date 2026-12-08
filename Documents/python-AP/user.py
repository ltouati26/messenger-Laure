class User:
    def __init__(self, id: int, name: str):
        self.id = id
        self.name = name

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name}

    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return cls(user_as_dict["id"], user_as_dict["name"])