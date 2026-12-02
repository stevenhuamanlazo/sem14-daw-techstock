from django.db import models


class Category(models.Model):
    name = models.CharField("nombre", max_length=80, unique=True)
    description = models.CharField("descripción", max_length=200, blank=True)

    class Meta:
        ordering = ["name"]

    def __str__(self):
        return self.name
