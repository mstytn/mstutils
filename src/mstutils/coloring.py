from __future__ import annotations

from enum import StrEnum


class cc(StrEnum):
    """ANSI escape codes for colored and styled console output."""

    HEADER = '\033[95m'
    OKBLUE = '\033[94m'
    OKCYAN = '\033[96m'
    OKGREEN = '\033[92m'
    WARNING = '\033[93m'
    FAIL = '\033[91m'
    E = '\033[0m'
    BOLD = '\033[1m'
    UNDERLINE = '\033[4m'


def setup_plt() -> None:
    """Configures Matplotlib with a dark background theme."""
    import matplotlib.pyplot as plt

    plt.style.use('dark_background')
    plt.rcParams['figure.facecolor'] = '#27292b'
    plt.rcParams['axes.facecolor'] = '#27292b'