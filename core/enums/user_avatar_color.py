from django.db import models


class UserAvatarColor(models.TextChoices):
    PRIMARY = 'primary',
    PINK = 'pink',
    RED = 'red',
    YELLOW = 'yellow',
    BLUE = 'blue',
    GREEN = 'green',
    PURPLE = 'purple',
    ORANGE = 'orange',
    GRAY = 'gray',
    AMBER = 'amber',
