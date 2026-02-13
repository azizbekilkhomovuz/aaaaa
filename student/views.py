from django.shortcuts import render
from django.http import HttpResponse
from database import PRODUCTS
from .models import Product, Category

# Create your views here.

# def studentlist(request):
   
#     return render(request,"index.html")

def salomat(request,operator,son1,son2):
    # pyright: ignore[reportUndefinedVariable]
    natija = 0
    if operator == "+":
        natija = son1 + son2
    elif operator == "-":
        natija = son1 - son2
    elif operator == "/":
        natija = son1 / son2
    elif operator == "*":
        natija = son1 * son2
    context = {
        "natija":natija,
        "operator":operator,
        "son1":son1,
        "son2":son2
    }
    return render(request,  "index.html", context)
    






# def categories(request):
#     PRODUCTS = {
#         "categories":{

#             "phones": [
#             {"id":1, "name": "Iphone 17 pro", "price":1450, "desc":"Iphone 17 pro yangi moddel yaxshi yengil qulay va tezkor", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ6MnkhUBLXN1jjxcOYBdidrmHE8vaAdgmpP0TsVE4k7PJi1YF-1mVd&usqp=CAE&s" },
#             {"id":2, "name": "Iphone 16", "price":1500, "desc":"Iphone 16 pro yangi moddel yaxshi yengil qulay va tezkor", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ6MnkhUBLXN1jjxcOYBdidrmHE8vaAdgmpP0TsVE4k7PJi1YF-1mVd&usqp=CAE&s" },
#             {"id":3, "name": "Iphone 17 pro max", "price":1700, "desc":"Iphone 17 pro max yangi moddel yaxshi yengil qulay va tezkor", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcQ6MnkhUBLXN1jjxcOYBdidrmHE8vaAdgmpP0TsVE4k7PJi1YF-1mVd&usqp=CAE&s" }
#             ],

#             "books": [
#             {"id":1, "name": "Garri potter", "price":300, "desc":"sarguzasht, fantastik, qiziqarli dostlikni va uni qadrlashni orgatadi kattalar va bolalar uchun mos keladi", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRSKy6P_ZC8NiwsCRK0_khnH_JkIF-OUK0gTs2EG6oAEg&s" },
#             {"id":2, "name": "mehrobda chayon", "price":150, "desc":"bu kitob qiziqarli", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRSKy6P_ZC8NiwsCRK0_khnH_JkIF-OUK0gTs2EG6oAEg&s" },
#             {"id":3, "name": "Sariq devni minib", "price":1700, "desc":"qiziqarli bolalar uchun  sargizasht va jasurlik haqida", "rasm":"https://encrypted-tbn0.gstatic.com/images?q=tbn:ANd9GcRSKy6P_ZC8NiwsCRK0_khnH_JkIF-OUK0gTs2EG6oAEg&s" }
#             ]
             
#         }
#     }

    



   


    return render(request, "product.html", context, id)


def studentget(request):
    html = """
       <h1>Student get</h1>

        <ul>
            <li>Student</li>
        </ul><br>
        <p>Ismi:Azizbek Familyasi:Ilkhomov Kursi:1</p>

"""

    return HttpResponse(html)


def studentcreate(request):
    html = """
  <h1>Student qoshish</h1>
    <input type="text">
"""
    return HttpResponse(html)





def get_products(request):
    context = Product.objects.all()
    categories = Category.objects.all()
    return render(request , "product.html" , {"products":context, "categories": categories})


def get_detail(request,id):
    product_id = id    
    product = Product.objects.get(id=product_id)
   
    return render(request ,"detail.html" , {"products":product})



def search_product(request):
    query = request.GET.get("query")
    product = Product.objects.filter(name__contains=query)

    return render(request , "results.html" , context={"results":product})





def filter_product(request):
    cat_id = request.GET.get("category")

    if cat_id != '0':
        natija = Product.objects.filter(category=cat_id)

    else:
        natija = Product.objects.all()    


    categories = Category.objects.all()

    return render(request, "product.html", {"product": natija, "categories": categories})      