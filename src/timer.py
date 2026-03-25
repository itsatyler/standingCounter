import time
from typing import Protocol


class BaseTimer(Protocol):
  def run(self) -> None:
    ...


class Timer(BaseTimer):
  def __init__(self, minutes: int):
    self.total_seconds = minutes * 60

  def run(self) -> None:
    remaining = self.total_seconds
    while remaining > 0:
      mins, secs = divmod(remaining, 60)
      print(f"  Time remaining: {mins:02d}:{secs:02d}", end="\r", flush=True)
      time.sleep(1)
      remaining -= 1
    print(" " * 30, end="\r")  # clear the line
