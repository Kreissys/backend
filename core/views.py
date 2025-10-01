from django.shortcuts import render
from rest_framework import viewsets, mixins
from .models import Product, TeamMember, PlayerStat, LiveSession
from .serializers import ProductSerializer, TeamMemberSerializer, PlayerStatSerializer, LiveSessionSerializer


class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    lookup_field = "slug"


class TeamViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = TeamMember.objects.all()
    serializer_class = TeamMemberSerializer


class PlayerStatViewSet(mixins.ListModelMixin, mixins.CreateModelMixin, mixins.UpdateModelMixin, viewsets.GenericViewSet):
    queryset = PlayerStat.objects.select_related("session").all()
    serializer_class = PlayerStatSerializer


class LiveSessionViewSet(mixins.ListModelMixin, viewsets.GenericViewSet):
    queryset = LiveSession.objects.prefetch_related("players").order_by("-started_at")
    serializer_class = LiveSessionSerializer