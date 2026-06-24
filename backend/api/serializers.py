from rest_framework import serializers
from .models import Book  # 从当前目录导入模型

class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'  # 序列化所有字段