
from rest_framework import serializers
from .models import Customer


class CustomerSerializer(serializers.ModelSerializer):

    name = serializers.CharField(max_length=100, allow_blank=False)
    email = serializers.EmailField(max_length=255)
    city = serializers.CharField(
        max_length=100,
        required=False,
        allow_null=True,
        allow_blank=False
    )

    class Meta:
        model = Customer
        fields = ['id', 'name', 'email', 'city']
        read_only_fields = ['id']

    def validate_name(self, value):
        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "Customer name cannot be empty."
            )

        return value

    def validate_email(self, value):
        value = value.strip().lower()

        queryset = Customer.objects.filter(email__iexact=value)

        if self.instance:
            queryset = queryset.exclude(pk=self.instance.pk)

        if queryset.exists():
            raise serializers.ValidationError(
                "This email already exists."
            )

        return value

    def validate_city(self, value):
        if value is None:
            return value

        value = value.strip()

        if not value:
            raise serializers.ValidationError(
                "City cannot be blank when provided."
            )

        return value
