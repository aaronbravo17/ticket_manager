from django.contrib.auth.models import AbstractUser, PermissionsMixin
from django.db import models

from applications.core.models import CoreModel
from applications.general.models import Company
from applications.security.managers import ModuleManager, MenuManager, FunctionalityManager


class User(AbstractUser, PermissionsMixin):
    username = models.CharField(max_length=30, unique=True)
    name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(max_length=100, unique=True)
    failed_attempts = models.IntegerField(default=0)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    USERNAME_FIELD = 'username'

    class Meta:
        db_table = 'seg_user'

    def __str__(self):
        return f'User = {{{self.id} - {self.username} - {self.email}}}'


class Module(CoreModel):
    name = models.CharField(max_length=100, unique=True)
    order = models.IntegerField(default=0)
    objects = ModuleManager()

    class Meta:
        db_table = 'seg_module'

    def __str__(self):
        return f'Module = {{{self.id} - {self.name}}}'


class Profile(CoreModel):
    company = models.ForeignKey(Company, on_delete=models.PROTECT, related_name='profiles')
    name = models.CharField(max_length=100, unique=True)
    title = models.CharField(max_length=100, blank=True, default='')
    observation = models.TextField(blank=True, default='')

    class Meta:
        db_table = 'seg_profile'

    def __str__(self):
        return f'Profile = {{{self.id} - {self.company} - {self.name}}}'


class ProfileModule(CoreModel):
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT, related_name='modules')
    module = models.ForeignKey(Module, on_delete=models.PROTECT, related_name='profiles')

    class Meta:
        db_table = 'seg_profile_module'
        unique_together = ['profile', 'module']

    def __str__(self):
        return f'ProfileModule = {{{self.id} - {self.profile} - {self.module}}}'


class UserProfile(CoreModel):
    user = models.ForeignKey(User, on_delete=models.PROTECT, related_name='profiles')
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT, related_name='users')

    class Meta:
        db_table = 'seg_user_profile'
        unique_together = ['user', 'profile']

    def __str__(self):
        return f'UserProfile = {{{self.id} - {self.user} - {self.profile}}}'


class Functionality(CoreModel):
    name = models.CharField(max_length=100, unique=True)
    url = models.CharField(max_length=100, unique=True)
    observation = models.TextField(blank=True, default='')
    objects = FunctionalityManager()

    class Meta:
        db_table = 'seg_functionality'

    def __str__(self):
        return f'Functionality = {{{self.id} - {self.name} - {self.url}}}'


class ProfileFunctionality(CoreModel):
    profile = models.ForeignKey(Profile, on_delete=models.PROTECT, related_name='functionalities')
    functionality = models.ForeignKey(Functionality, on_delete=models.PROTECT, related_name='profiles')

    class Meta:
        db_table = 'seg_profile_functionality'
        unique_together = ['profile', 'functionality']

    def __str__(self):
        return f'ProfileFunctionality = {{{self.id} - {self.profile} - {self.functionality}}}'


class Menu(CoreModel):
    name = models.CharField(max_length=100, unique=True)
    functionality = models.ForeignKey(Functionality, on_delete=models.PROTECT, related_name='menus',
                                      blank=True, null=True)
    module = models.ForeignKey(Module, on_delete=models.PROTECT, related_name='menus')
    menu_parent = models.ForeignKey('self', blank=True, null=True, on_delete=models.PROTECT, related_name='parent')
    order = models.PositiveSmallIntegerField(default=0)
    objects = MenuManager()

    class Meta:
        db_table = 'seg_menu'

    def __str__(self):
        return f'Menu = {{{self.id} - {self.module} - {self.functionality} - {self.name}}}'


class AuditLog(models.Model):
    action = models.CharField(max_length=3)
    user = models.CharField(max_length=30)
    date = models.DateTimeField(auto_now_add=True)
    ip_address = models.CharField(max_length=50)
    channel = models.CharField(max_length=8)
    summmary = models.TextField()
    event = models.CharField(max_length=30)
    entity = models.CharField(max_length=100)
    test = models.CharField(max_length=100)

    class Meta:
        db_table = 'seg_audit_log'
