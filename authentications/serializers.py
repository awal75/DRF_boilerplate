from django.shortcuts import render
from djoser.serializers import UserCreateSerializer as BaseUserCreateSerializer,UserSerializer as BaseUserSerializer,UserDeleteSerializer as BaseUserDeleteSerializer


from django.contrib.auth import get_user_model
User=get_user_model()


class UserCreateSerializer(BaseUserCreateSerializer):
    class Meta(BaseUserCreateSerializer.Meta):
        fields=['id','first_name','last_name','phone','email','password','date_of_birth','profile_picture']

class UserSerializer(BaseUserSerializer):
    class Meta(BaseUserSerializer.Meta):
       fields=['id','first_name','last_name','phone','bio','email','password','date_of_birth','address','city','country','profile_picture','is_active','is_staff','date_joined','updated_at','is_verified'] 
       read_only_fields=['id','email','password','date_of_birth','is_active','is_staff','date_joined','updated_at','is_verified'] 


 