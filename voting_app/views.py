from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import CustomUserCreationForm, CustomAuthenticationForm
from .models import Election, Candidate, Vote
from django.utils import timezone
from django.db.models import Count

# --- Authentication Views ---

def register_view(request):
    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(request, "Registration successful.")
            return redirect('home')
    else:
        form = CustomUserCreationForm()
    return render(request, 'voting_app/register.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = CustomAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            voter_id = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=voter_id, password=password)
            if user is not None:
                login(request, user)
                messages.info(request, f"You are now logged in as {voter_id}.")
                return redirect('home')
            else:
                messages.error(request, "Invalid Voter ID or password.")
        else:
            messages.error(request, "Invalid Voter ID or password.")
    form = CustomAuthenticationForm()
    return render(request, 'voting_app/login.html', {'form': form})

@login_required
def logout_view(request):
    logout(request)
    messages.info(request, "You have successfully logged out.")
    return redirect('login')

# --- Main Application Views ---

@login_required
def home_view(request):
    return render(request, 'voting_app/home.html')

@login_required
def ongoing_elections_view(request):
    """
    Allows the user to view the list of ongoing elections. [cite: 28]
    """
    now = timezone.now()
    elections = Election.objects.filter(start_date__lte=now, end_date__gte=now)
    return render(request, 'voting_app/ongoing_elections.html', {'elections': elections})

@login_required
def expired_elections_view(request):
    """
    Allows the user to view the list of expired elections. [cite: 30]
    """
    now = timezone.now()
    elections = Election.objects.filter(end_date__lt=now)
    return render(request, 'voting_app/expired_elections.html', {'elections': elections})

@login_required
def cast_vote_view(request, election_id):
    """
    Allows a user to cast their vote. [cite: 16, 29]
    """
    election = get_object_or_404(Election, pk=election_id)
    
    # Check if user has already voted
    if Vote.objects.filter(user=request.user, election=election).exists():
        messages.error(request, "You have already voted in this election.")
        return redirect('ongoing_elections')
    
    if request.method == 'POST':
        candidate_id = request.POST.get('candidate')
        if not candidate_id:
            messages.error(request, "You must select a candidate.")
        else:
            candidate = get_object_or_404(Candidate, pk=candidate_id)
            Vote.objects.create(user=request.user, election=election, candidate=candidate)
            messages.success(request, f"Your vote for {candidate.name} has been cast successfully!")
            return redirect('ongoing_elections')

    candidates = election.candidates.all()
    return render(request, 'voting_app/cast_vote.html', {'election': election, 'candidates': candidates})

@login_required
def election_results_view(request, election_id):
    """
    Allows admin and users to view the winner of an election. [cite: 13, 16, 31]
    """
    election = get_object_or_404(Election, pk=election_id)
    # Ensure only results for expired elections are shown
    if election.end_date > timezone.now():
        messages.error(request, "Cannot view results for an ongoing election.")
        return redirect('home')

    results = Candidate.objects.filter(election=election).annotate(vote_count=Count('vote')).order_by('-vote_count')
    
    return render(request, 'voting_app/election_results.html', {'election': election, 'results': results})

# --- Admin Views ---

@login_required
def admin_dashboard_view(request):
    """
    Admin can manage elections and candidates from here. [cite: 11, 22]
    """
    if not request.user.is_staff:
        messages.error(request, "You do not have permission to view this page.")
        return redirect('home')
    
    # Simple logic to pass all elections to the template for management
    elections = Election.objects.all()
    return render(request, 'voting_app/admin_dashboard.html', {'elections': elections})
