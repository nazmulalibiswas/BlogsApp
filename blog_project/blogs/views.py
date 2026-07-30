from django.shortcuts import render, redirect
from django.db.models import Q
from blogs.models import *

def home_view(request):
  blog_data = BlogModel.objects.all()
  context = {
    'blog_data' : blog_data
  }
  return render(request, 'home.html', context)


def blog_list(request):
  search_data = request.GET.get('search_data')
  blog_data = BlogModel.objects.all()
  if search_data:
    blog_data = BlogModel.objects.all()
  if search_data:
    blog_data = BlogModel.objects.filter(
      Q(title__icontains = search_data) |
      Q(author_name__icontains = search_data)
    )
  context = {
    'blog_data' : blog_data
  }

  return render(request, 'blog-list.html', context)

def add_blog_view(request):
  if request.method == 'POST':
    title = request.POST.get('title')
    author = request.POST.get('author')
    content = request.POST.get('content')
    category = request.POST.get('category')
    image = request.FILES.get('image')
    publish_date = request.POST.get('publish_date')

    BlogModel.objects.create(
      title = title,
      author_name = author,
      content = content,
      category = category,
      blog_image = image,
      publish_date = publish_date,
    )
    return redirect('blog_list') 

  return render(request, 'add-blog.html')

def edit_blog_view(request, b_id):
  blog_data = BlogModel.objects.get(id=b_id)
  if request.method == 'POST':
      title = request.POST.get('title')
      author = request.POST.get('author')
      content = request.POST.get('content')
      category = request.POST.get('category')
      image = request.FILES.get('image')
      publish_date = request.POST.get('publish_date')

      blog_data.title = title
      blog_data.author_name = author
      blog_data.content = content
      blog_data.category = category
      blog_data.publish_date = publish_date

      if image:
        blog_data.blog_image = image
      blog_data.save()

      return redirect('blog_list') 

  context = {
    'blog_data' : blog_data
  }
  return render(request, 'edit-blog.html', context)

def delete_blog_view(request, b_id):
  BlogModel.objects.get(id=b_id).delete()
  return redirect('blog_list')

def details_blog_view(request, b_id):

  blog_data = BlogModel.objects.get(id=b_id)

  context = {
    'blog_data' : blog_data
  }

  return render(request, 'details-blog.html', context)