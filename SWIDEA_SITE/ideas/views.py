from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.db.models import Count
from django.http import JsonResponse
from .models import Idea, DevTool, IdeaStar
from .forms import IdeaForm, DevToolForm


# ---------- 아이디어 ----------
def idea_list(request):
    sort = request.GET.get('sort', 'latest')
    ideas = Idea.objects.annotate(star_count=Count('stars'))

    if sort == 'stars':
        ideas = ideas.order_by('-star_count', '-created_at')
    elif sort == 'name':
        ideas = ideas.order_by('title')
    elif sort == 'oldest':
        ideas = ideas.order_by('created_at')
    else:
        ideas = ideas.order_by('-created_at')

    starred_ids = []
    if request.user.is_authenticated:
        starred_ids = list(IdeaStar.objects.filter(user=request.user).values_list('idea_id', flat=True))

    context = {'ideas': ideas, 'sort': sort, 'starred_ids': starred_ids}
    return render(request, 'ideas/idea_list.html', context)


def idea_detail(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    starred = False
    if request.user.is_authenticated:
        starred = IdeaStar.objects.filter(user=request.user, idea=idea).exists()
    return render(request, 'ideas/idea_detail.html', {'idea': idea, 'starred': starred})


@login_required
def idea_create(request):
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES)
        if form.is_valid():
            idea = form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm()
    return render(request, 'ideas/idea_form.html', {'form': form})


@login_required
def idea_update(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        form = IdeaForm(request.POST, request.FILES, instance=idea)
        if form.is_valid():
            form.save()
            return redirect('idea_detail', pk=idea.pk)
    else:
        form = IdeaForm(instance=idea)
    return render(request, 'ideas/idea_form.html', {'form': form, 'idea': idea})


@login_required
def idea_delete(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    if request.method == 'POST':
        idea.delete()
    return redirect('idea_list')


@login_required
@require_POST
def idea_star(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    star = IdeaStar.objects.filter(user=request.user, idea=idea)
    if star.exists():
        star.delete()
        starred = False
    else:
        IdeaStar.objects.create(user=request.user, idea=idea)
        starred = True
    return JsonResponse({'starred': starred, 'star_count': idea.stars.count()})


@login_required
@require_POST
def idea_interest(request, pk):
    idea = get_object_or_404(Idea, pk=pk)
    action = request.POST.get('action')
    if action == 'plus':
        idea.interest += 1
    elif action == 'minus':
        idea.interest -= 1
    idea.save()
    return JsonResponse({'interest': idea.interest})


# ---------- 개발툴 ----------
def devtool_list(request):
    devtools = DevTool.objects.all()
    return render(request, 'ideas/devtool_list.html', {'devtools': devtools})


def devtool_detail(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    ideas = devtool.ideas.all()
    return render(request, 'ideas/devtool_detail.html', {'devtool': devtool, 'ideas': ideas})


@login_required
def devtool_create(request):
    if request.method == 'POST':
        form = DevToolForm(request.POST)
        if form.is_valid():
            devtool = form.save()
            return redirect('devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm()
    return render(request, 'ideas/devtool_form.html', {'form': form})


@login_required
def devtool_update(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        form = DevToolForm(request.POST, instance=devtool)
        if form.is_valid():
            form.save()
            return redirect('devtool_detail', pk=devtool.pk)
    else:
        form = DevToolForm(instance=devtool)
    return render(request, 'ideas/devtool_form.html', {'form': form, 'devtool': devtool})


@login_required
def devtool_delete(request, pk):
    devtool = get_object_or_404(DevTool, pk=pk)
    if request.method == 'POST':
        devtool.delete()
    return redirect('devtool_list')