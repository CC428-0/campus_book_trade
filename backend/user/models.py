from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.utils.translation import gettext_lazy as _

class CustomUserManager(BaseUserManager):
    """自定义用户管理器，用于创建用户和超级用户"""
    
    def create_user(self, phone_number, password=None, **extra_fields):
        """创建普通用户"""
        if not phone_number:
            raise ValueError(_('用户必须提供手机号码'))
        
        user = self.model(phone_number=phone_number, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user
    
    def create_superuser(self, phone_number, password=None, **extra_fields):
        """创建超级用户"""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        
        if extra_fields.get('is_staff') is not True:
            raise ValueError(_('超级用户必须设置 is_staff=True'))
        if extra_fields.get('is_superuser') is not True:
            raise ValueError(_('超级用户必须设置 is_superuser=True'))
        
        return self.create_user(phone_number, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    """自定义用户模型，使用手机号码作为唯一标识"""
    
    phone_number = models.CharField(
        _('手机号码'),
        max_length=15,
        unique=True,
        help_text=_('必填。11位手机号码'),
        error_messages={
            'unique': _('该手机号码已被注册'),
        },
    )
    
    # 可选字段
    email = models.EmailField(
        _('电子邮箱'),
        blank=True,
        null=True,
        unique=False,  # 邮箱不再作为唯一标识
    )
    
    is_active = models.BooleanField(
        _('活跃状态'),
        default=True,
        help_text=_('标记用户是否活跃，取消选中代替删除账户'),
    )
    
    is_staff = models.BooleanField(
        _('管理员权限'),
        default=False,
        help_text=_('标记用户是否可以访问管理后台'),
    )
    
    date_joined = models.DateTimeField(
        _('注册日期'),
        auto_now_add=True,
    )
    
    # 使用手机号码作为用户名
    USERNAME_FIELD = 'phone_number'
    
    # 创建用户时需要的额外字段
    REQUIRED_FIELDS = []
    
    objects = CustomUserManager()
    
    class Meta:
        verbose_name = _('用户')
        verbose_name_plural = _('用户')
    
    def __str__(self):
        return self.phone_number
    
    def clean(self):
        """验证手机号码格式"""
        super().clean()
        # 可以添加手机号码格式验证逻辑