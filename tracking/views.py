from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .forms import WeightEntryForm
from .models import WeightEntry
from django.core.paginator import Paginator
from datetime import datetime

# @login_required
# def add_weight(request):
#     existing = WeightEntry.objects.filter(user=request.user, date=datetime.today().date())
#     if existing.exists():
#         return render(request, 'tracking/error.html', {'message': 'You have already added weight for today.'})
    
#     if request.method == 'POST':
#         form = WeightEntryForm(request.POST)
#         if form.is_valid():
#             entry = form.save(commit=False)
#             entry.user = request.user
#             entry.save()
#             return redirect('list_weights')
#     else:
#         form = WeightEntryForm()
#     return render(request, 'tracking/add_weight.html', {'form': form})

@login_required
def add_weight(request):
    from django.utils.timezone import now

    start_of_day = now().replace(hour=0, minute=0, second=0, microsecond=0)
    end_of_day = now().replace(hour=23, minute=59, second=59, microsecond=999999)

    existing = WeightEntry.objects.filter(user=request.user, date__range=(start_of_day, end_of_day))
    if existing.exists():
        return render(request, 'tracking/error.html', {'message': 'You have already added weight for today.'})

    if request.method == 'POST':
        form = WeightEntryForm(request.POST)
        if form.is_valid():
            entry = form.save(commit=False)
            entry.user = request.user
            entry.save()
            return redirect('list_weights')
    else:
        form = WeightEntryForm()
    return render(request, 'tracking/add_weight.html', {'form': form})


@login_required
def list_weights(request):
    entries = WeightEntry.objects.filter(user=request.user).order_by('-date')
    
    paginator = Paginator(entries, 2)  # 2 per page
    page = request.GET.get('page')
    entries = paginator.get_page(page)
    return render(request, 'tracking/list_weights.html', {'entries': entries})

@login_required
def edit_weight(request, pk):
    entry = get_object_or_404(WeightEntry, pk=pk, user=request.user)
    if request.method == 'POST':
        form = WeightEntryForm(request.POST, instance=entry)
        if form.is_valid():
            form.save()
            return redirect('list_weights')
    else:
        form = WeightEntryForm(instance=entry)
    return render(request, 'tracking/edit_weight.html', {'form': form})

# @login_required
# def delete_weight(request, pk):
#     entry = get_object_or_404(WeightEntry, pk=pk, user=request.user)
#     # if request.method == 'POST':
#     entry.delete()
#     return redirect('list_weights')
#     # return render(request, 'tracking/error.html', {'message': 'Deletion only via POST method.'})

@login_required
def delete_weight(request, pk):
    entry = get_object_or_404(WeightEntry, pk=pk, user=request.user)

    if request.method == 'POST':
        entry.delete()
        return redirect('list_weights')

    return render(request, 'tracking/confirm_delete.html', {'entry': entry})


# @login_required
# def weight_loss(request):
#     result = None
#     if request.method == 'POST':
#         start_date = request.POST.get('start_date')
#         end_date = request.POST.get('end_date')
#         try:
#             weights = WeightEntry.objects.filter(user=request.user, date__range=[start_date, end_date]).order_by('date')
#             if weights.exists():
#                 result = weights.last().weight - weights.first().weight
#             else:
#                 result = "No records found in that range."
#         except:
#             result = "Invalid input."
#     return render(request, 'tracking/weight_loss.html', {'result': result})

@login_required
def weight_loss(request):
    result = None
    if request.method == 'POST':
        try:
            from datetime import datetime

            start_str = request.POST.get('start_date') + " 00:00:00"
            end_str = request.POST.get('end_date') + " 23:59:59"

            start_date = datetime.strptime(start_str, "%Y-%m-%d %H:%M:%S")
            end_date = datetime.strptime(end_str, "%Y-%m-%d %H:%M:%S")

            weights = WeightEntry.objects.filter(user=request.user, date__range=(start_date, end_date)).order_by('date')
            
            if weights.exists():
                result = weights.last().weight - weights.first().weight
            else:
                result = "No records found in that range."

        except Exception as e:
            result = "Invalid input."
    
    return render(request, 'tracking/weight_loss.html', {'result': result})
