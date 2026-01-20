from django.db import models

# Create your models here.

class Category(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name



class Tovar(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)

    main_category = models.ForeignKey(
            Category,
            on_delete=models.CASCADE,
            related_name='main_tovars',
            null=True,
            blank=True
        )

    categories = models.ManyToManyField(
            Category,
            related_name='tovars',
            blank=True
        )

    def __str__(self):
        return self.name
