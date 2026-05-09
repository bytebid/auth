from dataclasses import dataclass

@dataclass(frozen=True)
class Config:
    ##############
    redisUrl : str
    ##############
    developer:str
    ##############