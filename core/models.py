from django.db import models
from django.utils import timezone


class Product(models.Model):
    slug = models.SlugField(unique=True, default="guantes-hapticos")
    name = models.CharField(max_length=120)
    tagline = models.CharField(max_length=200, blank=True)
    description = models.TextField(blank=True)
    hero_image = models.URLField(blank=True)
    release_date = models.DateField(null=True, blank=True)


    def __str__(self):
        return self.name


class Spec(models.Model):
    product = models.ForeignKey(Product, related_name="specs", on_delete=models.CASCADE)
    name = models.CharField(max_length=120)
    value = models.CharField(max_length=200)
    order = models.PositiveIntegerField(default=0)


    class Meta:
        ordering = ["order", "id"]


class PriceTier(models.Model):
    product = models.ForeignKey(Product, related_name="prices", on_delete=models.CASCADE)
    name = models.CharField(max_length=80)
    price_usd = models.DecimalField(max_digits=8, decimal_places=2)
    features = models.TextField(help_text="Bullets separadas por \n")
    is_most_popular = models.BooleanField(default=False)


class TeamMember(models.Model):
    name = models.CharField(max_length=120)
    role = models.CharField(max_length=120)
    bio = models.TextField(blank=True)
    photo = models.URLField(blank=True)


class UseCase(models.Model):
    product = models.ForeignKey(Product, related_name="use_cases", on_delete=models.CASCADE)
    title = models.CharField(max_length=120)
    body = models.TextField()


class LiveSession(models.Model):
    started_at = models.DateTimeField(default=timezone.now)
    active = models.BooleanField(default=True)


class PlayerStat(models.Model):
    session = models.ForeignKey(LiveSession, related_name="players", on_delete=models.CASCADE)
    nickname = models.CharField(max_length=60)
    progress = models.PositiveIntegerField(default=0) # 0..100
    updated_at = models.DateTimeField(auto_now=True, null=True, blank=True)


    class Meta:
        unique_together = ("session", "nickname")


    @staticmethod
    def aggregates():
        qs = PlayerStat.objects.all()
        total = qs.count()
        active = qs.filter(progress__lt=100).count()
        finished = qs.filter(progress=100).count()
        top = list(qs.order_by("-progress").values("nickname", "progress")[:10])
        return {
            "total_players": total,
            "active_players": active,
            "finished_players": finished,
            "top10": top,
        }