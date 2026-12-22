from pydantic import BaseModel, field_validators

class Person(BaseModel):
    firstName:str
    lastName:str
    @field_validators('firstName','lastName')
    def checkCapitalised(cls,v):
        if not v.istitle():
            raise ValueError('Names must be capitalised')
        return v