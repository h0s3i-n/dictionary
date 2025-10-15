import datetime

from django.shortcuts import render
from django.views import View
from django.views.generic import ListView, CreateView

from dict.models import Word, Language, Meaning, Post


def index(request):
    languages = Language.objects.all()
    words = Word.objects.all()
    context = {
        'languages': languages,
        'words': words,
    }
    return render(request, 'index.html', context)


def meaning(request):
    word1 = request.POST.get('word')
    word = Word.objects.filter(title=word1).first()
    std = '<p>ممد</p>'
    num2 = 20

    date1 = datetime.date.today()
    print(date1.year)
    context = {
        'word': word,
        'original_word': word1,
        'std': std,
        'num2': num2,
    }
    return render(request, 'words.html', context)


def reverse_meaning(request):
    meaning1 = request.POST.get('meaning')
    m = Meaning.objects.filter(meaning=meaning1).first()
    word = m.wordrn.all()

    context = {
        'word2': word,

    }
    return render(request, 'base_template.html', context)


def words_by_language(request, pk):
    language = Language.objects.get(id=pk)
    words = Word.objects.filter(language=language)
    context = {
        'words': words,
    }
    return render(request, 'words.html', context)


# def get_create_word(request):
#     context = {
#         'languages': Language.objects.all(),
#         'meanings': Meaning.objects.all(),
#     }
#     return render(request, 'create_word.html', context)
#
#
# def create_word(request):
#     data = request.POST
#     meaning1 = Meaning.objects.get(id=int(data['meaning']))
#     language1 = Language.objects.get(id=int(data['language']))
#     word = Word.objects.create(language=language1, title=data['title'])
#     word.save()
#     return render(request, 'create_word.html')


class CreateWord(View):
    def get(self, request):
        context = {
            'languages': Language.objects.all(),
            'meanings': Meaning.objects.all(),
        }
        return render(request, 'create_word.html', context)

    def post(self, request):
        data = request.POST
        meaning1 = Meaning.objects.get(id=int(data['meaning']))
        language1 = Language.objects.get(id=int(data['language']))
        word = Word.objects.create(language=language1, title=data['title'])
        word.save()
        return render(request, 'create_word.html')


class PostsGeneric(ListView):
    model = Post
    template_name = 'post_lists.html'
    context_object_name = 'posts'
    ordering = ('created_at',)
    queryset = Post.objects.filter(is_active=True)

class AddPost(CreateView):
    model = Post
    fields = '__all__'
    template_name = 'add_post.html'
    success_url = '/posts_list/'
