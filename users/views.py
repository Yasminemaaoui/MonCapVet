from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import CustomUserCreationForm, CustomAuthenticationForm

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
        messages.error(request, 'Nom d\'utilisateur ou mot de passe incorrect.')
    else:
        form = CustomAuthenticationForm()
    return render(request, 'users/login.html', {'form': form})

def inscription_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            # NE PAS connecter automatiquement l'utilisateur
            # login(request, user)  # ⛔ SUPPRIMER CETTE LIGNE
            
            # Récupérer le nom d'utilisateur pour le message
            username = form.cleaned_data.get('username')
            messages.success(request, f'Le compte avec le nom "{username}" est créé avec succès! Veuillez vous connecter.')
            
            return redirect('login')  # Rediriger vers la page de login
    else:
        form = CustomUserCreationForm()
    return render(request, 'users/inscription.html', {'form': form})

def forgot_password_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        try:
            user = User.objects.get(username=username, email=email)
            # Stocker l'ID de l'utilisateur dans la session
            request.session['reset_user_id'] = user.id
            messages.info(request, 'Veuillez maintenant définir votre nouveau mot de passe.')
            return redirect('reset_password')
        except User.DoesNotExist:
            messages.error(request, 'Aucun utilisateur trouvé avec ces informations.')
    return render(request, 'users/forgot_password.html')

def reset_password_view(request):
    # Récupérer l'ID utilisateur de la session
    user_id = request.session.get('reset_user_id')
    
    if not user_id:
        messages.error(request, 'Session expirée. Veuillez recommencer la procédure.')
        return redirect('forgot_password')
    
    try:
        user = User.objects.get(id=user_id)
    except User.DoesNotExist:
        messages.error(request, 'Utilisateur non trouvé.')
        return redirect('forgot_password')
    
    if request.method == 'POST':
        new_password = request.POST.get('new_password')
        confirm_password = request.POST.get('confirm_password')
        
        if new_password == confirm_password:
            # Réinitialiser le mot de passe
            user.set_password(new_password)
            user.save()
            
            # Nettoyer la session
            if 'reset_user_id' in request.session:
                del request.session['reset_user_id']
            
            messages.success(request, 'Mot de passe modifié avec succès! Vous pouvez maintenant vous connecter.')
            return redirect('login')
        else:
            messages.error(request, 'Les mots de passe ne correspondent pas.')
    
    return render(request, 'users/reset_password.html')

@login_required
def dashboard_view(request):
    return render(request, 'users/dashboard.html')

def logout_view(request):
    logout(request)
    return redirect('login')

@login_required
def ajouter_animal_view(request):
    return render(request, 'users/ajouter_animal.html')

@login_required
def modifier_animal_view(request):
    return render(request, 'users/modifier_animal.html')