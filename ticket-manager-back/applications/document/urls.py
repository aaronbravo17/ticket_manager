from django.urls import re_path

from applications.document.views import FileUploadView, FileUploadView2, Report

app_name = 'document'
urlpatterns = [
    re_path('upload/', FileUploadView.as_view(), name='file_upload'),
    re_path('upload2/', FileUploadView2.as_view(), name='file_upload2'),
    re_path('report/', Report.as_view(), name='report'),
]
