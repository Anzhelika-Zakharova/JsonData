from django.shortcuts import render
from django.http import JsonResponse
from django.core.serializers.json import DjangoJSONEncoder

# Create your views here.

def company_info(request):
    info = {
        "name": "AwesomeCorp",
        "founded": "2020",
        "employees": ["Angelika","Angelika","Angelika"]
    }
    return JsonResponse(info)

def project_list(request):
    names_list = ["Project Alpha", "Project Beta", "Project Gamma"]
    return JsonResponse(names_list,safe=False)

class Car:
    def __init__(self, model, year, price):
        self.model = model
        self.year = year
        self.price = price

class CarEncoder(DjangoJSONEncoder):
    def default(self, obj):
        if isinstance(obj, Car):
            return{"model": obj.model, "year": obj.year, "price": obj.price}
        return super().default(obj)
    
def car_detail(request):
    example_car = Car("Audi",2025,150000.99)
    return JsonResponse(example_car, safe=False, encoder=CarEncoder)