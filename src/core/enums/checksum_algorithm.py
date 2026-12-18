from django.db import models


class ChecksumAlgorithm(models.TextChoices):
    SHA1_FILE = "sha1"
    SHA1_PATH = "sha1-path"
