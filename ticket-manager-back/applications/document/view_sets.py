from knox.auth import TokenAuthentication
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from applications.core.model_registry import get_model_and_serializer
from applications.core.pagination import CustomNumberPagination
from applications.core.utils_functions import build_query_filter


class FilteredModelViewSet(viewsets.ModelViewSet):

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

class GenericFilteredViewSet(viewsets.ModelViewSet):
    """
    ViewSet genérico que resuelve modelo y serializer
    a partir del nombre enviado en la petición.
    """

    http_method_names = ['post', 'put', 'delete']
    pagination_class = CustomNumberPagination
    pagination_class.page_size = 20
    authentication_classes = (TokenAuthentication,)
    permission_classes = (IsAuthenticated,)

    _model = None
    _serializer_class = None

    def _resolve_model_and_serializer(self):
        if not self._model or not self._serializer_class:
            model_name = self.request.data.get("model")
            if not model_name:
                raise ValueError("Debes enviar el campo 'model' en la petición")
            self._model, self._serializer_class = get_model_and_serializer(model_name)

    def get_queryset(self):
        self._resolve_model_and_serializer()
        base_queryset = self._model.objects.all()
        filters = self.request.data.get("filters", []) if isinstance(self.request.data, dict) else []
        return build_query_filter(base_queryset, filters)

    def get_serializer_class(self):
        self._resolve_model_and_serializer()
        return self._serializer_class

    def create(self, request, *args, **kwargs):
        if isinstance(request.data, dict) and "filters" in request.data:
            queryset = self.get_queryset()
            page = self.paginate_queryset(queryset)
            if page is not None:
                serializer = self.get_serializer(page, many=True)
                return self.get_paginated_response(serializer.data)
            serializer = self.get_serializer(queryset, many=True)
            return Response(serializer.data)

        return super().create(request, *args, **kwargs)