
class Channel:
    def __init__(self, id: int, name: str, member_ids):
        self.id = id
        self.name = name
        self.member_ids = member_ids

    def to_dict(self) -> dict:
        return {"id": self.id, "name": self.name, "member_ids": self.member_ids}

    @classmethod
    def from_dict(cls, channel_as_dict: dict) -> 'Channel':
        return cls(channel_as_dict["id"],
                   channel_as_dict["name"],
                   channel_as_dict["member_ids"])