from pydantic import BaseModel,Field
from typing import Literal 

class CustomerData(BaseModel):

    step: int = Field(..., ge=1, description="Time step of the transaction")
    type: Literal['DEBIT','TRANSFER','CASH_IN','CASH_OUT','PAYMENT']
    amount: float = Field(ge=0, description="Transaction amount")   
    nameOrig: str = Field( description="Origin account ID")   
    oldbalanceOrg: float = Field(ge=0, description="Original balance of origin account")
    newbalanceOrig: float = Field(ge=0, description="New balance of origin account")    
    nameDest: str = Field(description="Destination account ID")
    oldbalanceDest: float = Field(ge=0, description="Original balance of destination account")
    newbalanceDest: float = Field(ge=0, description="New balance of destination account")