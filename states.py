#so now we are creating a graph
#and the first thing you create is a state 


import os

#1 typed DICT

from typing import TypeDict

class State(TypeDict):
    topic : str
    summary : str
    score : int

#2 pydantic model approach it is good at data validation

from pydantic import BaseModel, field_validator

class State(BaseModel):
    topic: str
    summary: str = ""
    score: int

    @field_validator
    def score_positive(cls,v):
        if v < 0:
            raise ValueError("Score must be positive")
        return v

#3 python dataclass 
#standard pyhton dataclass but it is used very rarely

from dataclasses import dataclass, field

@dataclass
class State:
    topic: str
    summary: str = ""
    messages : list = field(default_factory=list)

from langgraph.graph import MessageState

class State(MessageState):
    user_name: str
    language: str
     