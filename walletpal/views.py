from django.contrib.auth import authenticate, login, logout
from django.db import IntegrityError
from django.http import HttpResponse, HttpResponseRedirect, JsonResponse
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from .forms import ExpenseForm
from django.db.models import Sum, Count
from django.utils import timezone 



from .models import User, Expense, Category

def expense_summary(request):
    if request.user.is_authenticated:

        # Total expenses
        total_expenses = Expense.objects.filter(user=request.user).aggregate(total_amount=Sum('amount'))['total_amount'] or 0

        # Expense breakdown by category
        category_breakdown = Expense.objects.filter(user=request.user).values('categories__name').annotate(total=Sum('amount'))

        # Top spending categories
        top_categories = Category.objects.annotate(total=Sum('expense__amount')).order_by('-total')[:5]

        # Average expense per category
        average_expenses = Category.objects.annotate(average=Sum('expense__amount') / Count('expense')).order_by('-average')

        context = {
            'total_expenses': total_expenses,
            'category_breakdown': category_breakdown,
            'top_categories': top_categories,
            'average_expenses': average_expenses,
        }

        return render(request, 'walletpal/expense_summary.html', context)
    else:
        # Handle the case where the user is not authenticated
        return render(request, 'walletpal/login.html')


def login_view(request):
    if request.method == "POST":

        # Attempt to sign user in
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        # Check if authentication successful
        if user is not None:
            login(request, user)
            return HttpResponseRedirect(reverse("expense_summary"))
        else:
            return render(request, "walletpal/login.html", {
                "message": "Invalid username and/or password."
            })
    else:
        return render(request, "walletpal/login.html")


def logout_view(request):
    logout(request)
    return HttpResponseRedirect(reverse("expense_summary"))


def register(request):
    if request.method == "POST":
        username = request.POST["username"]
        email = request.POST["email"]

        # Ensure password matches confirmation
        password = request.POST["password"]
        confirmation = request.POST["confirmation"]
        if password != confirmation:
            return render(request, "walletpal/register.html", {
                "message": "Passwords must match."
            })

        # Attempt to create new user
        try:
            user = User.objects.create_user(username, email, password)
            user.save()
        except IntegrityError:
            return render(request, "walletpal/register.html", {
                "message": "Username already taken."
            })
        login(request, user)
        return HttpResponseRedirect(reverse("expense_summary"))
    else:
        return render(request, "walletpal/register.html")
    

def expense_list(request):
    expenses = Expense.objects.filter(user=request.user)
    return render(request, 'walletpal/expense_list.html', {
        'expenses': expenses
        })


def add_expense(request):
    if request.method == 'POST':
        form = ExpenseForm(request.POST)
        if form.is_valid():
            expense = form.save(commit=False)
            expense.user = request.user
            expense.date = timezone.now()  # Set the date before saving
            expense.save()

            # Process categories
            categories = form.cleaned_data['categories']
            new_category = form.cleaned_data['new_category']

            if new_category:
                # Create a new category
                category, created = Category.objects.get_or_create(name=new_category)
                expense.categories.add(category)
            else:
                # Add selected categories
                expense.categories.set(categories)

            return redirect('expense_list')
    else:
        form = ExpenseForm()
    return render(request, 'walletpal/add_expense.html', {
        'form': form
        })


def edit_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    if request.method == 'POST':
        form = ExpenseForm(request.POST, instance=expense)
        if form.is_valid():
            form.save()
            return redirect('expense_list')
    else:
        form = ExpenseForm(instance=expense)
    return render(request, 'walletpal/edit_expense.html', {
        'form': form, 
        'expense': expense
        })


def delete_expense(request, expense_id):
    expense = get_object_or_404(Expense, id=expense_id, user=request.user)
    if request.method == 'POST':
        expense.delete()
        return redirect('expense_list')
    return render(request, 'walletpal/delete_expense.html', {
        'expense': expense
        })


