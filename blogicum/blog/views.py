from django.http import Http404
from django.shortcuts import render


IND = " " * 23

TEXT0 = "\n".join([
    "Наш корабль, застигнутый в открытом море",
    IND + "страшным штормом, потерпел крушение.",
    IND + "Весь экипаж, кроме меня, утонул; я же,",
    IND + "несчастный Робинзон Крузо, был выброшен",
    IND + "полумёртвым на берег этого проклятого острова,",
    IND + "который назвал островом Отчаяния.",
])

TEXT1 = "\n".join([
    "Проснувшись поутру, я увидел, что наш корабль сняло",
    IND + "с мели приливом и пригнало гораздо ближе к берегу.",
    IND + "Это подало мне надежду, что, когда ветер стихнет,",
    IND + "мне удастся добраться до корабля и запастись едой и",
    IND + "другими необходимыми вещами. Я немного приободрился,",
    IND + "хотя печаль о погибших товарищах не покидала меня.",
    IND + "Мне всё думалось, что, останься мы на корабле, мы",
    IND + "непременно спаслись бы. Теперь из его обломков "
    "мы могли бы",
    IND + "построить баркас, на котором и выбрались бы из этого",
    IND + "гиблого места.",
])

TEXT2 = "\n".join([
    "Всю ночь и весь день шёл дождь и дул сильный",
    IND + "порывистый ветер. 25 октября.  Корабль за ночь разбило",
    IND + "в щепки; на том месте, где он стоял, торчат какие-то",
    IND + "жалкие обломки,  да и те видны только во время отлива.",
    IND + "Весь этот день я хлопотал  около вещей: укрывал и",
    IND + "укутывал их, чтобы не испортились от дождя.",
])


posts = [
    {
        'id': 0,
        'location': 'Остров отчаянья',
        'date': '30 сентября 1659 года',
        'category': 'travel',
        'text': TEXT0,
    },
    {
        'id': 1,
        'location': 'Остров отчаянья',
        'date': '1 октября 1659 года',
        'category': 'not-my-day',
        'text': TEXT1,
    },
    {
        'id': 2,
        'location': 'Остров отчаянья',
        'date': '25 октября 1659 года',
        'category': 'not-my-day',
        'text': TEXT2,
    },
]


def index(request):
    context = {'posts': list(reversed(posts))}
    return render(request, 'blog/index.html', context)


def post_detail(request, id):
    try:
        post = posts[id]
    except (IndexError, KeyError):
        raise Http404(f'Пост с id={id} не найден')
    return render(request, 'blog/detail.html', {'post': post})


def category_posts(request, category_slug):
    category_posts_list = [
        post for post in posts if post['category'] == category_slug
    ]
    context = {
        'category': category_slug,
        'posts': list(reversed(category_posts_list)),
    }
    return render(request, 'blog/category.html', context)
