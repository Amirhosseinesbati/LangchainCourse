"""Reversible local draft state for the Agent UI teaching project."""
from dataclasses import dataclass, field

FIXTURES = {
    "hours": "The example support desk is open from 09:00 to 17:00.",
    "returns": "The example policy allows returns within seven days.",
}


class VersionConflict(Exception):
    pass


@dataclass(frozen=True)
class Revision:
    number: int
    text: str
    event: str


@dataclass
class DraftDesk:
    _revisions: list[Revision] = field(default_factory=lambda: [Revision(0, "", "start")], init=False)
    _feedback: list[tuple[int, str]] = field(default_factory=list, init=False)

    @property
    def current(self) -> Revision:
        return self._revisions[-1]

    @property
    def history(self) -> tuple[Revision, ...]:
        return tuple(self._revisions)

    @property
    def feedback(self) -> tuple[tuple[int, str], ...]:
        return tuple(self._feedback)

    def _append(self, text: str, expected: int, kind: str) -> Revision:
        if expected != self.current.number:
            raise VersionConflict("The draft changed; refresh before applying the edit")
        updated = Revision(number=expected+1, text=text, event=kind)
        self._revisions.append(updated)
        return updated

    def propose(self, topic: str, expected: int) -> Revision:
        if topic not in FIXTURES:
            raise KeyError("No matching source; no draft generated")
        return self._append(FIXTURES[topic], expected, "draft")

    def edit(self, text: str, expected: int) -> Revision:
        cleaned = text.strip()
        if not cleaned or len(cleaned) > 1000:
            raise ValueError("An edited draft must have 1–1,000 characters")
        return self._append(cleaned, expected, "edit")

    def restore(self, previous: int, expected: int) -> Revision:
        if previous < 0 or previous >= self.current.number:
            raise ValueError("Choose an existing earlier revision")
        return self._append(self._revisions[previous].text, expected, "restore")

    def record_feedback(self, verdict: str, expected: int) -> None:
        if expected != self.current.number:
            raise VersionConflict("Feedback must refer to the current revision")
        if verdict not in {"helpful", "needs_correction"}:
            raise ValueError("Unknown feedback")
        self._feedback.append((expected, verdict))
