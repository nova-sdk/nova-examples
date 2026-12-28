"""View model implementation for background worker example."""

from collections.abc import Callable
from time import sleep


class ViewModel:
    """View model implementation for background worker example."""

    def __init__(self) -> None:
        self.runs = 0

    def do_work(self, progress: Callable[[str, int], None]) -> None:
        self.runs += 1

        steps = [
            "Starting Processing…",
            "Making Dreams Come True…",
            "Herding Neutrons…",
            "Politely Asking the Data to Cooperate…",
            "Reticulating Splines…",
            "Consulting the Laws of Physics…",
            "Blaming the Outliers…",
            "Adding Error Bars for Credibility…",
            "Preparing for Reviewer #2…",
            "Acting Like It Was Easy…",
        ]

        for i, message in enumerate(steps, start=1):
            progress(message, i * 100 // len(steps))
            sleep(5)

            # Fail every other run.
            if self.runs % 2 == 0:
                raise Exception("intentional failure to demonstrate error handling")
