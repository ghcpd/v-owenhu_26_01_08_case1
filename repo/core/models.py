
from django.db import models

class Order(models.Model):
    status = models.CharField(max_length=20)
    metadata = models.JSONField(null=True, blank=True)

    def is_active(self):
        return self.status not in ['cancelled', 'expired']
