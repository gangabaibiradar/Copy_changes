from django.http import HttpResponse
def home_view(request):
  response = HttpResponse("This is home page")
  return response
