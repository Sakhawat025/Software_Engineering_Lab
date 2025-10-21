from django.shortcuts import render

def customerStories_view(request):
    return render(request, 'customerStories.html')

def userCommunity_view(request):
    return render(request, 'userCommunity.html')