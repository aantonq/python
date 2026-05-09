from colorama import Fore, init
from project.alert.Enum import AlertLevel
''' Бібліотека та кольори для кольорового виводу в консоль '''
init(autoreset=True)
ORANGE = "\033[38;2;255;165;0m"
LEVEL_COLORS = {
    AlertLevel.INFO: Fore.GREEN,
    AlertLevel.WARNING: Fore.YELLOW,
    AlertLevel.DANGER: ORANGE,
    AlertLevel.CRITICAL: Fore.RED}

def color_alert(level):
    return LEVEL_COLORS[level]

def color_status(is_safe):
    return (Fore.GREEN + "OK") if is_safe else (Fore.RED + "НЕБЕЗПЕКА") 