from django.shortcuts import render

def my_view(request):
    context={'CHAVE':'valor'}
    return print(context)