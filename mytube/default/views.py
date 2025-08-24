from django.shortcuts import render

async def global_page(request):
    return render(request, 'default/globals/main.html')