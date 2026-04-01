from rest_framework import serializers
from .models import Prod

class Prodserializer(serializers.Serializer):
    pk=serializers.IntegerField(read_only=True)
    name=serializers.CharField()
    sizes=serializers.CharField()
    price=serializers.FloatField()

    def create(self,validated_data):
        return Prod.objects.create(**validated_data)

    def update(self,instance,validated_data):
        instance.name=validated_data.get("name",instance.name)
        instance.sizes=validated_data.get("sizes",instance.sizes)
        instance.price=validated_data.get("price",instance.price)
        instance.save()
        return instance

