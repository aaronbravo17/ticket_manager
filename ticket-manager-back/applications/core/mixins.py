from rest_framework import status
from rest_framework.decorators import action
from rest_framework.response import Response


class DeleteMultipleMixin:

    @action(detail=False, methods=['post'], url_path='delete-multiple')
    def delete_multiple(self, request):
        queryset = self.get_queryset().filter(pk__in=request.data)
        if (queryset):
            queryset.delete()
            return Response(status=status.HTTP_204_NO_CONTENT)
        return Response(status=status.HTTP_400_BAD_REQUEST)
