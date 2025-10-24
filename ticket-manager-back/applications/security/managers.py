from django.db.models import Q

from applications.core.managers import GeneralManager


class ModuleManager(GeneralManager):

    def get_modules_by_user(self, user):
        return self.filter(
            Q(profiles__profile__in=user.profiles.values_list('profile', flat=True)) &
            Q(status='ACT')
        ).distinct().order_by('order')


class MenuManager(GeneralManager):

    def get_menus_by_module(self, module):
        return self.filter(
            Q(menu_parent__isnull=True) &
            Q(module=module)
        ).order_by('order')


class FunctionalityManager(GeneralManager):
    def get_functionalities_by_user(self, user):
        return self.filter(
            Q(profiles__profile__in=user.profiles.values_list('profile', flat=True)) &
            Q(status='ACT')
        ).distinct()
