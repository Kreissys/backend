from django.db.models.signals import post_save
from django.dispatch import receiver
from asgiref.sync import async_to_sync
from channels.layers import get_channel_layer
from .models import PlayerStat


@receiver(post_save, sender=PlayerStat)
def broadcast_stats(sender, instance, **kwargs):
    from .models import PlayerStat # evitar import circular
    data = PlayerStat.aggregates()
    channel_layer = get_channel_layer()
    async_to_sync(channel_layer.group_send)(
        "live_stats",
        {"type": "stats.update", "data": data}
    )