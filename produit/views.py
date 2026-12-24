from django.shortcuts import render

# Create your views here.
def list_produit(request):
  return render(request, 'produit/list_produit.html')