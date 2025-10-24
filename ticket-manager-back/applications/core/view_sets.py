from auditlog.context import set_actor
from django.core.cache import cache
from rest_framework import viewsets, status
from rest_framework.response import Response

from applications.core.model_registry import get_model_and_serializer
from applications.core.pagination import CustomNumberPagination
from applications.core.utils_functions import build_query_filter


class AuditlogActorMixin:

    def get_client_ip(self):
        x_forwarded_for = self.request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = self.request.META.get('REMOTE_ADDR')
        return ip

    def perform_create(self, serializer):
        user = getattr(self.request, 'user', None)
        ip = self.get_client_ip()
        if user and user.is_authenticated:
            with set_actor(user, remote_addr=ip):
                serializer.save()
        else:
            serializer.save()

    def perform_update(self, serializer):
        user = getattr(self.request, 'user', None)
        ip = self.get_client_ip()
        if user and user.is_authenticated:
            with set_actor(user, remote_addr=ip):
                serializer.save()
        else:
            serializer.save()

    def perform_destroy(self, instance):
        user = getattr(self.request, 'user', None)
        ip = self.get_client_ip()
        if user and user.is_authenticated:
            with set_actor(user, remote_addr=ip):
                instance.delete()
        else:
            instance.delete()


class FilteredModelViewSet(AuditlogActorMixin, viewsets.ModelViewSet):

    def get_base_queryset(self):
        if hasattr(self, 'queryset') and self.queryset is not None:
            return self.queryset
        elif hasattr(self, 'model') and self.model is not None:
            return self.model.objects
        else:
            raise NotImplementedError("Debes definir 'queryset' o 'model' en el ViewSet")

    def get_queryset(self):
        base_queryset = self.get_base_queryset()
        filters = self.request.data.get('filters', []) if isinstance(self.request.data, dict) else []
        return build_query_filter(base_queryset, filters)

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, dict) and 'filters' in request.data:
            queryset = self.get_queryset()
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)

        return super().create(request, *args, **kwargs)


class GenericFilteredViewSet(AuditlogActorMixin, viewsets.ModelViewSet):
    http_method_names = ['get','post', 'put', 'delete']
    pagination_class = CustomNumberPagination
    pagination_class.page_size = None
    # authentication_classes = (TokenAuthentication,)
    # permission_classes = (IsAuthenticated,)

    _model = None
    _serializer_class = None

    def _resolve_model_and_serializer(self):
        if not self._model or not self._serializer_class:
            model_name = self.request.data.get("model") or self.request.query_params.get("model")
            if not model_name:
                raise ValueError("Debes enviar el campo 'model' en la petición")
            self._model, self._serializer_class = get_model_and_serializer(model_name)

    def get_queryset(self):
        self._resolve_model_and_serializer()
        base_queryset = self._model.objects.all()
        filters = self.request.data.get("filters", []) if isinstance(self.request.data, dict) else []
        queryset = build_query_filter(base_queryset, filters)
        return queryset

    def get_serializer_class(self):
        self._resolve_model_and_serializer()
        return self._serializer_class

    def list(self, request, *args, **kwargs):
        response = super(GenericFilteredViewSet, self).list(request, *args, **kwargs)
        return response

    def retrieve(self, request, *args, **kwargs):
        response = super(GenericFilteredViewSet, self).retrieve(request, *args, **kwargs)
        return response

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, dict) and "filters" in request.data:
            cache_key = None
            if request.data["model"] == 'destination':
                cache_key = "destinations:list"
                cache_data = cache.get(cache_key)
                if cache_data:
                    return Response({"results": cache_data})
            if not "order_by" in request.data or len(request.data["order_by"]) == 0:
                queryset = self.get_queryset().order_by("-id")
            else:
                orders = request.data["order_by"]
                queryset = self.get_queryset().order_by(*orders)
            if not 'page_size' in request.data:
                self.pagination_class.page_size = self._model.objects.count()
            else:
                self.pagination_class.page_size = request.data["page_size"]
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                cache.set(cache_key, serializer.data, timeout=60*60)
                return self.get_paginated_response(serializer.data)
            serializer = self.get_serializer(queryset, many=True)
            cache.set(cache_key, serializer.data, timeout=60*60)
            return Response(serializer.data)
        else:
            model_fields = self.request.data.get("model_fields")
            if not model_fields:
                return Response({"msg": "Debes enviar el campo 'model_fields' en la petición"},
                                status=status.HTTP_400_BAD_REQUEST)
            model_fields = request.data.get("model_fields", {})
            mutable_data = request.data.copy()
            mutable_data.update(model_fields)
            mutable_data.pop("model_fields", None)
            serializer = self.get_serializer(data=mutable_data)
            serializer.is_valid(raise_exception=True)
            self.request._full_data = mutable_data
            response = super(GenericFilteredViewSet, self).create(request, *args, **kwargs)
            cache.delete('destinations:list')
            return response

    def update(self, request, *args, **kwargs):
        model_fields = self.request.data.get("model_fields")
        if not model_fields:
            return Response({"msg": "Debes enviar el campo 'model_fields' en la petición"},
                            status=status.HTTP_400_BAD_REQUEST)
        model_fields = request.data.get("model_fields", {})
        mutable_data = request.data.copy()
        mutable_data.update(model_fields)
        mutable_data.pop("model_fields", None)
        serializer = self.get_serializer(data=mutable_data)
        serializer.is_valid(raise_exception=True)
        self.request._full_data = mutable_data
        response = super(GenericFilteredViewSet, self).update(request, *args, **kwargs)
        cache.delete('destinations:list')
        return response

    def destroy(self, request, *args, **kwargs):
        response = super(GenericFilteredViewSet, self).destroy(request, *args, **kwargs)
        cache.delete('destinations:list')
        return response
