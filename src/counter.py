from typing import Optional, Protocol


class BaseCounter(Protocol):
  count: Optional[int]

  def add(self, interval: int = None):
    ...

  def subtract(self, interval: int = None):
    ...

  def reset(self):
    ...


class Counter(BaseCounter):
  def __init__(self):
    self.count: int = 0

  def add(self, interval: int = 1):
    self.count += interval
    return self.count

  def subtract(self, interval: int = 1):
    self.count -= interval
    return self.count

  def reset(self):
    self.count = 0
    return self.count
