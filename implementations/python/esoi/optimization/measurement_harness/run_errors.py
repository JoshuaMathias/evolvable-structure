"""The errors a run raises: it cannot start as asked, or an arm is pending on the network (an offline run's refused model command is ``OfflineViolation``, beside the meter that refuses it)."""
from __future__ import annotations


class RunError(ValueError):
    """The run cannot start as asked (no such implementation, no case selected); the message says what to change."""


class PendingNetwork(RunError):
    """The arm declares a network requirement and ``ESOI_OFFLINE=1`` is set: it is pending, not failed, and nothing was started."""


class NothingDue(RunError):
    """Nothing the plan would run can run now: it informs, it is not a failure, and nothing was started."""
