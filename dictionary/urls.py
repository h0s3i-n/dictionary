
from django.contrib import admin
from django.urls import path

from dict.views import index, meaning, reverse_meaning, words_by_language, CreateWord, PostsGeneric, AddPost

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', index, name='index'),
    path('meaning/', meaning, name='meaning'),
    path('words_by_language/<int:pk>', words_by_language, name='words_by_language'),
    path('reverse_meaning/', reverse_meaning, name='reverse_meaning'),
    path('create_word/', CreateWord.as_view(), name='create_word'),
    path('posts_list/', PostsGeneric.as_view(), name='posts_list'),
    path('add_post/', AddPost.as_view(), name='add_post'),
]