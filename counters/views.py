from django.shortcuts import render
from .models import Champion, CounterMatchup


def counter_search(request):
    champions = Champion.objects.all().order_by('name')
    matchups = []
    selected_champion = None

    enemy_id = request.GET.get('enemy')

    if enemy_id:
        try:
            selected_champion = Champion.objects.get(id=enemy_id)

            matchups = CounterMatchup.objects.filter(
                enemy=selected_champion
            ).select_related('counter').order_by('-strength')

        except Champion.DoesNotExist:
            selected_champion = None

    return render(request, 'counters/search.html', {
        'champions': champions,
        'matchups': matchups,
        'selected_champion': selected_champion,
    })