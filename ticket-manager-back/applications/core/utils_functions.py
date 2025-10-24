from datetime import datetime

import pandas as pd
from django.db.models import Q


def image_upload_path(instance, filename):
    # Esto crea una ruta del tipo: media/images/2025/07/14/nombre.jpg
    today = datetime.now()
    return f'images/{today.year}/{today.month:02}/{today.day:02}/{filename}'


def file_upload_path(instance, filename):
    today = datetime.now()
    return f'documents/{today.year}/{today.month:02}/{today.day:02}/{filename}'


def build_query_filter(queryset, filters):
    if filters:
        q_objects = Q()

        for f in filters:
            field = f.get("field")
            op = f.get("operator")
            value = f.get("value")
            if not (field and op and value is not None):
                continue
            if op == "startsWith":
                q_objects &= Q(**{f"{field}__istartswith": value})
            elif op == "contains":
                q_objects &= Q(**{f"{field}__icontains": value})
            elif op == "notContains":
                q_objects &= ~Q(**{f"{field}__icontains": value})
            elif op == "endsWith":
                q_objects &= Q(**{f"{field}__iendswith": value})
            elif op == "equals":
                q_objects &= Q(**{f"{field}__exact": value})
            elif op == "notEquals":
                q_objects &= ~Q(**{f"{field}__exact": value})
            elif op == "lt":
                q_objects &= Q(**{f"{field}__lt": value})
            elif op == "lte":
                q_objects &= Q(**{f"{field}__lte": value})
            elif op == "gt":
                q_objects &= Q(**{f"{field}__gt": value})
            elif op == "gte":
                q_objects &= Q(**{f"{field}__gte": value})
            elif op == "dateIs":
                q_objects &= Q(**{f"{field}__exact": value})
            elif op == "dateIsNot":
                q_objects &= ~Q(**{f"{field}__exact": value})
            elif op == "dateBefore":
                q_objects &= Q(**{f"{field}__lt": value})
            elif op == "dateAfter":
                q_objects &= Q(**{f"{field}__gt": value})

        return queryset.filter(q_objects)
    return queryset


def get_file(request):
    file_obj = request.data.get('file')
    return file_obj


def get_rows(request):
    file_obj = request.data.get('file')
    df = pd.read_excel(file_obj.file)
    df = df.where(pd.notnull(df), None)

    results = []
    for index, row in df.iterrows():
        results.append(row)
    return results
