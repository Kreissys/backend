from rest_framework import serializers
from .models import Product, Spec, PriceTier, TeamMember, UseCase, PlayerStat, LiveSession


class SpecSerializer(serializers.ModelSerializer):
    class Meta:
        model = Spec
        fields = ["id", "name", "value", "order"]


class PriceTierSerializer(serializers.ModelSerializer):
    class Meta:
        model = PriceTier
        fields = ["id", "name", "price_usd", "features", "is_most_popular"]


class UseCaseSerializer(serializers.ModelSerializer):
    class Meta:
        model = UseCase
        fields = ["id", "title", "body"]


class ProductSerializer(serializers.ModelSerializer):
    specs = SpecSerializer(many=True, read_only=True)
    prices = PriceTierSerializer(many=True, read_only=True)
    use_cases = UseCaseSerializer(many=True, read_only=True)


    class Meta:
        model = Product
        fields = ["id", "slug", "name", "tagline", "description", "hero_image", "release_date", "specs", "prices", "use_cases"]


class TeamMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = TeamMember
        fields = ["id", "name", "role", "bio", "photo"]


class PlayerStatSerializer(serializers.ModelSerializer):
    class Meta:
        model = PlayerStat
        fields = ["id", "nickname", "progress", "updated_at", "session"]


class LiveSessionSerializer(serializers.ModelSerializer):
    players = PlayerStatSerializer(many=True, read_only=True)


    class Meta:
        model = LiveSession
        fields = ["id", "started_at", "active", "players"]