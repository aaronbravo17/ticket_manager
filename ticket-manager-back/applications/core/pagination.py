from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination


class CustomNumberPagination(PageNumberPagination):
    page_size = 0
    page_size_query_param = 'page_size'
    max_page_size = 100


class CustomLimitOffsetPagination(LimitOffsetPagination):
    default_limit = 0
    max_limit = 100