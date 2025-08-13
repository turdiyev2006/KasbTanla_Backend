from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Profile
from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework_simplejwt.tokens import RefreshToken

class RegisterSerializer(serializers.ModelSerializer):
    full_name = serializers.CharField(required=False, allow_blank=True)
    age = serializers.IntegerField(required=False, allow_null=True)
    gender = serializers.CharField(required=False, allow_blank=True)

    class Meta:
        model = User
        fields = ["username", "email", "password", "full_name", "age", "gender"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        full_name = validated_data.pop("full_name", "")
        age = validated_data.pop("age", None)
        gender = validated_data.pop("gender", "")
        user = User.objects.create_user(**validated_data)
        Profile.objects.create(user=user, full_name=full_name, age=age, gender=gender)
        return user

class ProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source="user.username", read_only=True)
    email = serializers.EmailField(source="user.email", read_only=True)
    class Meta:
        model = Profile
        fields = ["username","email","full_name","age","gender"]

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        # Custom fieldlar qo‘shish
        token['username'] = user.username
        token['email'] = user.email
        if hasattr(user, 'first_name'):
            token['first_name'] = user.first_name
        if hasattr(user, 'last_name'):
            token['last_name'] = user.last_name

        return token