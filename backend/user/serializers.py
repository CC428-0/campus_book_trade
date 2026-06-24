from rest_framework import serializers
from django.contrib.auth.models import get_user_model
CustomUser = get_user_model()

#用户注册与登录
class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    
    class Meta:
        model = CustomUser
        fields = ['email', 'password', 'phone']  # 根据你的字段调整

    def create(self, validated_data):
        user = CustomUser.objects.create_user(**validated_data)
        return user
    
    
#用户个人信息管理
class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['id', 'email', 'phone', 'avatar', 'address']
        read_only_fields = ['email']  # 邮箱不可修改
        
        
    