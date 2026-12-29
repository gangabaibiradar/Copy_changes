from django.http import HttpRespons
def home_view(request):
  response = HttpResponse("This is home page")
  return response
