from django.http import HttpResponse

def properties_list(request):
    return HttpResponse("Список недвижимости (тест)")