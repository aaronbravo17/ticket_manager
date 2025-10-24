import os

from knox.auth import TokenAuthentication
from pyreportjasper import PyReportJasper
from rest_framework import status
from rest_framework.parsers import MultiPartParser
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from applications.core.utils_functions import get_file, get_rows
from applications.document.models import Document
from applications.general.models import Company


class FileUploadView(APIView):
    parser_classes = [MultiPartParser]
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def put(self, request, format=None):
        file = get_file(request)
        documento = Document(company=Company.objects.get(pk=3), file=file)
        documento.save()
        return Response(status=status.HTTP_204_NO_CONTENT)


class FileUploadView2(APIView):
    parser_classes = [MultiPartParser]
    authentication_classes = (TokenAuthentication,)
    permission_classes = [IsAuthenticated]

    def put(self, request, format=None):
        rows = get_rows(request)
        print(rows)
        return Response(status=status.HTTP_200_OK)


class Report(APIView):
    # Rutas absolutas
    def get(self, request, format=None):
        os.environ['JAVA_HOME'] = r"C:\Users\Aaron Bravo\.jdks\ms-17.0.14"
        os.environ['PATH'] = os.environ['JAVA_HOME'] + r"\bin;" + os.environ['PATH']
        os.environ['PYREPORTJASPER_VERBOSE'] = '1'
        base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        input_file = os.path.join(base_dir, 'reportes', 'ol_0037.jasper')
        output_file = os.path.join(base_dir, 'reportes', 'salida', 'ol_0037')

        # Configurar el reporte
        report = PyReportJasper()

        report.config(
            input_file=input_file,
            output_file=output_file,
            output_formats=["xls"],  # también: "xls", "docx"
            parameters={
                "ID_CLIENTE": 123,  # parámetros que definiste en iReport
            },
            db_connection={
                'driver': 'postgres',
                'username': 'postgres',
                'password': 'postgres',
                'host': 'localhost',
                'database': 'logica',
                'port': '5432'
            }
        )

        # Procesar el reporte
        report.process_report()

        # Devolver el PDF como respuesta
        with open(output_file + ".pdf", 'rb') as pdf:
            response = Response(pdf.read(), content_type='application/pdf')
            response['Content-Disposition'] = 'inline; filename="reporte.pdf"'
            return response