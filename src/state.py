from datetime import date, timedelta
from typing import Dict, Any, Protocol, Optional
from dataclasses import dataclass

@dataclass(frozen=True)
class MemoryRecord:
  id: int
  date: str
  level: int
  cycles_completed: int
  standing_minutes: int
  sitting_minutes: int
  
  def __post_init__(self):
    if self.id is None:
      raise ValueError("An id is required to save memory.")
    if self.level not in {1,2,3}:
      raise ValueError("Invalid level. must be in 1, 2, or 3.")
    if not isinstance(self.date, str):
      raise TypeError(f"Date must be a string, got {type(self.date).__name__}")
    if self.cycles_completed is None or self.cycles_completed <= 0:
      raise ValueError("Cycles completed must be greater than 0.")
    if self.standing_minutes is None or self.standing_minutes <= 0:
        raise ValueError("Standing minutes must be greater than 0.")
    if self.sitting_minutes is None or self.sitting_minutes <= 0:
        raise ValueError("Sitting minutes must be greater than 0.")

class BaseState(Protocol):
  def save(self) -> Dict[str, Dict[str, Any]]:
    ...
  
  def load(self, file_path:str, memory: MemoryRecord | Dict[str, Dict[str, Any]]) -> MemoryRecord | Dict[str, Dict[str, Any]]:
    ...


class MemoryState(BaseState):
  def __init__(self, memory: Optional[MemoryRecord]):
    self.memory = memory
  
  def save(self) -> Dict[str, Dict[str, Any]]:
    raise NotImplementedError
  
  def load(self, file_path: str, memory: MemoryRecord | Dict[str, Dict[str, Any]]) -> MemoryRecord | Dict[str, Dict[str, Any]]:
    raise NotImplementedError