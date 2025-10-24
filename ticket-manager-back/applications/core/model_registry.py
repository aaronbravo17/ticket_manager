from applications.general.models import Employee, ProductCategory, Company
from applications.general.serializers import EmployeeSerializer, ProductCategorySerializer, CompanySerializer
from applications.personas.models import Department, Person
from applications.personas.serializers import DepartmentSerializer, PersonSerializer
from applications.security.models import Functionality, User
from applications.security.serializers import FunctionalitySerializer, UserSerializer
from applications.tickets.models import Destination, Reservation
from applications.tickets.serializers import ReservationSerializer, DestinationSerializer

MODEL_REGISTRY = {
    'employee': {
        'model': Employee,
        'serializer': EmployeeSerializer,
    },
    'functionality': {
        'model': Functionality,
        'serializer': FunctionalitySerializer,
    },
    'product_category': {
        'model': ProductCategory,
        'serializer': ProductCategorySerializer,
    },
    'department': {
        'model': Department,
        'serializer': DepartmentSerializer,
    },
    'person': {
        'model': Person,
        'serializer': PersonSerializer,
    },
    'company': {
        'model': Company,
        'serializer': CompanySerializer,
    },
    'user': {
        'model': User,
        'serializer': UserSerializer,
    },
    'destination': {
        'model': Destination,
        'serializer': DestinationSerializer,
    },
    'reservation': {
        'model': Reservation,
        'serializer': ReservationSerializer,
    }
}


def get_model_and_serializer(name: str):
    name = name.lower()
    if name not in MODEL_REGISTRY:
        raise AttributeError(f'Model {name} not found')
    return MODEL_REGISTRY[name]['model'], MODEL_REGISTRY[name]['serializer']