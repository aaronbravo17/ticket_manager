from rest_framework import serializers
from rest_framework.authtoken.serializers import AuthTokenSerializer

from applications.security.models import Module, Menu, Functionality, User


class ModuleSerializer(serializers.ModelSerializer):
    menu = serializers.SerializerMethodField()

    class Meta:
        model = Module
        fields = '__all__'

    def get_menu(self, obj):
        menu = Menu.objects.get_menus_by_module(module=obj).order_by('order')
        return MenuSerializer(menu, many=True).data


class FunctionalitySerializer(serializers.ModelSerializer):
    class Meta:
        model = Functionality
        fields = '__all__'


class MenuSerializer(serializers.ModelSerializer):
    children = serializers.SerializerMethodField()
    functionality = FunctionalitySerializer(read_only=True)

    class Meta:
        model = Menu
        fields = '__all__'

    def get_children(self, obj):
        children = Menu.objects.filter(menu_parent=obj).order_by('order')
        return MenuSerializer(children, many=True).data


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'


class UserSerializerSelf(serializers.ModelSerializer):
    modules = serializers.SerializerMethodField()
    functionalities = serializers.SerializerMethodField()

    class Meta:
        model = User
        fields = '__all__'

    def get_modules(self, obj):
        modules = Module.objects.get_modules_by_user(user=obj).order_by('order')
        return ModuleSerializer(modules, many=True).data

    def get_functionalities(self, obj):
        functionalities = Functionality.objects.get_functionalities_by_user(user=obj)
        return FunctionalitySerializer(functionalities, many=True).data
