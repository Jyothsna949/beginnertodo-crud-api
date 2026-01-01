# users/serializers.py
from rest_framework import serializers
from django.contrib.auth import get_user_model

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        # username is required because your model inherits AbstractUser
        fields = ['username', 'email', 'password', 'name']

    def create(self, validated_data):
        # Create user with required fields
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data['email'],
            password=validated_data['password']
        )

        if 'name' in validated_data:
            user.name = validated_data['name']
            user.save()
        
        return user
        
