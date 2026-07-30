from django.urls import path
from blogs.views import *

urlpatterns = [
  path('', home_view, name='home_view'),
  path('blog-list/', blog_list, name='blog_list'),
  path('add-blog/',add_blog_view, name="add_blog_view"),
  path('delete-blog/<str:b_id>/',delete_blog_view, name="delete_blog_view"),
  path('edit-blog/<str:b_id>/',edit_blog_view, name="edit_blog_view"),
  path('details-blog/<str:b_id>/', details_blog_view, name='details_blog_view'),
]
