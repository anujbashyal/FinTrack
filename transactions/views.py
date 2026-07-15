from django.shortcuts import render

def dashboard(request):
    return render(request, 'transactions/dashboard.html')

def transaction_list(request):
    # Logic to fetch and display transactions
    return render(request, 'transactions/transactions_list.html')    
