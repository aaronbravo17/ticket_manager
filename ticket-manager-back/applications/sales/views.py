from knox.auth import TokenAuthentication
from knox.models import AuthToken
from rest_framework.generics import ListAPIView
from rest_framework.permissions import IsAuthenticated

from applications.sales.models import Product
from applications.sales.serializers import ProductSerializer


# Create your views here.
class ProductByCodeOrNameListView(ListAPIView):
    serializer_class = ProductSerializer
    authentication_classes = [TokenAuthentication, ]
    permission_classes = [IsAuthenticated, ]

    def get_queryset(self):
        kword = self.request.GET.get('kword', None)
        if kword is not None:
            return Product.objects.filter_by_code_and_name(kword=kword)
        return None

    # class ListUsers(APIView):
    #     """
    #     View to list all users in the system.
    #
    #     * Requires token authentication.
    #     * Only admin users are able to access this view.
    #     """
    #     authentication_classes = [authentication.TokenAuthentication]
    #     permission_classes = [permissions.IsAdminUser]
    #
    #     def get(self, request, format=None):
    #         """
    #         Return a list of all users.
    #         """
    #         usernames = [user.username for user in User.objects.all()]
    #         return Response(usernames)
