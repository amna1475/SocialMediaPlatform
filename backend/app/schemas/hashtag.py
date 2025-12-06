from pydantic import BaseModel

class HashtagBase(BaseModel):
    tag_name: str

class HashtagCreate(HashtagBase):
    pass

class Hashtag(HashtagBase):
    tag_id: int
    
    class Config:
        from_attributes = True

