"""UI dialogs package — re-exports all dialogs for backward-compatible imports."""

from ui.dialogs.about_dialog import AboutDialog
from ui.dialogs.book_dialogs import BookPoemDialog
from ui.dialogs.caesar_dialogs import BruteForceDialog, KeyDialog
from ui.dialogs.trithemius_dialogs import (
    KnownPlaintextAttackDialog,
    TrithemiusKeywordDialog,
    TrithemiusLinearKeyDialog,
    TrithemiusQuadraticKeyDialog,
)

__all__ = [
    "AboutDialog",
    "BookPoemDialog",
    "BruteForceDialog",
    "KeyDialog",
    "KnownPlaintextAttackDialog",
    "TrithemiusKeywordDialog",
    "TrithemiusLinearKeyDialog",
    "TrithemiusQuadraticKeyDialog",
]

