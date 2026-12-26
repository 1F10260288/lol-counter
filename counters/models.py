from django.db import models


class Champion(models.Model):
    name = models.CharField(max_length=50, unique=True)
    lane = models.CharField(max_length=20)

    image_url = models.URLField(
        blank=True,
        verbose_name="チャンピオン画像URL"
    )

    def __str__(self):
        return self.name


class CounterMatchup(models.Model):
    enemy = models.ForeignKey(
        Champion,
        on_delete=models.CASCADE,
        related_name='countered_by'
    )

    counter = models.ForeignKey(
        Champion,
        on_delete=models.CASCADE,
        related_name='counters'
    )

    strength = models.IntegerField(default=3)
    reason = models.TextField()
    win_rate = models.FloatField(null=True, blank=True)

    def __str__(self):
        return f'{self.counter} vs {self.enemy}'