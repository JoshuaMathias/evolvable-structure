"""The errors a run raises: it cannot start as asked, or an arm is pending on the network (an offline run's refused model command is ``OfflineViolation``, beside the meter that refuses it)."""
from __future__ import annotations


class RunError(ValueError):
    """The run cannot start as asked (no such implementation, no case selected); the message says what to change."""


class SetupError(RunError):
    """A file the run reads, such as its cases, can't be read: nothing was measured, so it says nothing about the implementation."""


class NoCases(SetupError, FileNotFoundError):
    """The component has no file of cases in this project."""


class PendingNetwork(RunError):
    """The arm declares a network requirement and ``ESOI_OFFLINE=1`` is set: it is pending, not failed, and nothing was started."""


class NothingDue(RunError):
    """Nothing the plan would run can run now: it informs, it is not a failure, and nothing was started."""


class TierNotReached(RunError):
    """The cases are of a tier whose earlier stages have not passed for this implementation: nothing was started, and it is no failure of the arm."""
