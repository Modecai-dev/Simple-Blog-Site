from django.shortcuts import render, redirect
from app.models import Category, Post

# Create your views here.
def homePage(request):
    all_posts = Post.objects.all()
    categories = Category.objects.all()

    context = {
        'posts': all_posts,
        'category': categories
    }

    return render(request, 'index.html', context)


def addPage(request):
    if request.method == 'POST':
        body = request.POST
        s_title = body.get("title")
        s_content = body.get("content")
        s_date = body.get("date")
        s_category = body.get('category')

        if type(s_category) == "str":
            message = "We need an ID not a String!"
            print(message)
            return render(request, 'add.html', {'message': message})
        else:
            print("We got an ID!")

            all_category = Category.objects.get(id = s_category)

            new_post = Post(
                title = s_title,
                content = s_content,
                created_at = s_date,
                category = all_category
            )
            new_post.save()
            return redirect('/')

    return render(request, 'add.html')


def categoryPage(request, category_id):
    category = Category.objects.get(id = category_id)
    posts = Post.objects.filter(category=category)

    context = {
        'category': category,
        "posts": posts,
        "categories": Category.objects.all() 
    }

    return render(request, 'category.html', context)


def viewPage(request, post_id):
    selected_post =  Post.objects.get(id = post_id)

    context = {
        "post": selected_post
    }

    return render(request, 'view.html', context)


def editPage(request, post_id):
    selected_post = Post.objects.get(id = post_id)
    category = Category.objects.all()
    if request.method == 'POST':
        body = request.POST
        s_title = body.get("title")
        s_content = body.get("content")
        s_category = body.get("category")
        selected_post.title = s_title
        selected_post.content = s_content
        selected_post.category = Category.objects.get(id = s_category)
        selected_post.save()
        return redirect('/')
    
    context = {
        'post': selected_post,
        'category': category
    }

    return render(request, 'edit.html', context)


def deletePage(request, post_id):
    selected_post = Post.objects.get(id =  post_id)
    if request.method == 'POST':
        selected_post.delete()
        return redirect('/')
    
    context = {
        'post': selected_post
    }

    return render(request, 'delete.html', context)