from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Salon, TimeSlot, Product

# class RegisterSerializer(serializers.ModelSerializer):
#     password = serializers.CharField(
#         write_only=True,
#         min_lenght = 8
#     )

#     class Meta:
#         model = User
#         fields = ['username', 'email', 'password']
        
#     def create(self, validate_data):
#         return User.objects.create_user(**validate_data)
    
class SalonSerializer(serializers.ModelSerializer):
    class Meta:
        model = Salon
        fields = "__all__"
        
        
class TimeSerializer(serializers.ModelSerializer):
    class Meta:
        model = TimeSlot
        fields = "__all__"
        read_only_fields = ['client']
        
class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = "__all__"
        