from django.db import models

from applications.core.models import CoreModel
from applications.core.utils_functions import file_upload_path


class Document(CoreModel):
    from applications.general.models import Company
    company = models.ForeignKey(Company, on_delete=models.PROTECT)
    name = models.CharField(max_length=100 ,blank=True, null=True)
    description = models.TextField(blank=True, null=True)
    file = models.FileField(upload_to=file_upload_path)
    file_type = models.CharField(max_length=100, blank=True, null=True)
    file_name = models.CharField(max_length=100, blank=True, null=True)
    size = models.IntegerField(blank=True, null=True)

    class Meta:
        db_table = 'doc_document'

    def save(self, *args, **kwargs):
        if self.file:
            self.size = self.file.size  # Tamaño en bytes
            self.file_name = self.file.name.split('/')[-1]  # Solo el nombre del archivo
            self.file_type = self.file.file.content_type if hasattr(self.file, 'file') else ''
        super().save(*args, **kwargs)
