from .counter import Counter
from .notifier import notify
from .timer import Timer

LEVELS = {
  1: {"sit": 45, "stand": 15},
  2: {"sit": 30, "stand": 30},
  3: {"sit": 15, "stand": 45},
}


class App:
  def __init__(self):
    self.counter = Counter()

  def run(self):
    print("=== Sit/Stand Reminder ===")
    print("  Select a level:")
    print("    1 - Sit 45 min / Stand 15 min")
    print("    2 - Sit 30 min / Stand 30 min")
    print("    3 - Sit 15 min / Stand 45 min")

    choice = input("\n  Level (1/2/3): ").strip()
    while choice not in ("1", "2", "3"):
      choice = input("  Invalid choice. Level (1/2/3): ").strip()

    level = LEVELS[int(choice)]
    sit_minutes = level["sit"]
    stand_minutes = level["stand"]

    print(f"\n  Level {choice} selected — Sit: {sit_minutes} min | Stand: {stand_minutes} min")
    print("  Press Ctrl+C to stop\n")

    try:
      while True:
        cycle = self.counter.add()

        # Sit phase
        print(f"[Cycle {cycle}] SIT DOWN!")
        notify("Sit Down!", f"Cycle {cycle} — time to sit for {sit_minutes} minutes.")
        timer = Timer(sit_minutes)
        timer.run()

        # Stand phase
        print(f"[Cycle {cycle}] STAND UP!")
        notify("Stand Up!", f"Cycle {cycle} — time to stand for {stand_minutes} minutes.")
        timer = Timer(stand_minutes)
        timer.run()

    except KeyboardInterrupt:
      print(f"\n\nDone! Completed {self.counter.count} full cycle(s).")
