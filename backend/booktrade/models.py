from django.db import models
from django.conf import settings  # 导入 settings

# Create your models here.
class Book(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=6, decimal_places=2)
    seller = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    cover_img = models.ImageField(upload_to='covers/', blank=True)
    # 使用 settings.AUTH_USER_MODEL 引用自定义用户模型
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,  # 修改此处
        on_delete=models.CASCADE,
        related_name='owned_books'  # 可选：设置反向关联名称
    )
    status = models.CharField(
    max_length=20,
    choices=[('available', '可借阅'), ('borrowed', '已借出')],
    default='available'
)

    def __str__(self):
        return self.title


