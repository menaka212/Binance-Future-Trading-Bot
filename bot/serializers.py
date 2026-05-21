from rest_framework import serializers

class OrderSerializer(serializers.Serializer):

    symbol = serializers.CharField()
    side = serializers.CharField()
    type = serializers.CharField()
    quantity = serializers.FloatField()
    price = serializers.FloatField(required=False)