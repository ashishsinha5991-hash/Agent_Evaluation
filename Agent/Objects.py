from pydantic import BaseModel,Field


class Answer(BaseModel):
    answer: str = Field(description="The answer that is needed for user questions")
    conversation: bool = Field(description="This is an indicator to know if the conversation" \
    "should continue or not. if the agent has made the decision about the refund this should be false" \
    "if the conversation should continue then its True", default=True)

class PurchaseItem(BaseModel):
    name: str = Field(description="The name of the purchased item")
    