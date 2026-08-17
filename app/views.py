from django.shortcuts import render

# Create your views here.

def jinja_printing_tag(request):
    d={"name":"Aarti","age":27}
    return render(request,'jinja_printing_tag.html',d)
