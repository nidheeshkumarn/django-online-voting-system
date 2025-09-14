# In voting_app/models.py

from django.db import models
from django.contrib.auth.models import AbstractBaseUser, BaseUserManager, PermissionsMixin
from django.conf import settings

# --- Custom User Manager and Model for Voter ID Login ---

class CustomUserManager(BaseUserManager):
    """
    Custom manager for our CustomUser model.
    """
    def create_user(self, voter_id, password=None, **extra_fields):
        if not voter_id:
            raise ValueError('The Voter ID must be set')
        user = self.model(voter_id=voter_id, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, voter_id, password=None, **extra_fields):
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)
        return self.create_user(voter_id, password, **extra_fields)

class CustomUser(AbstractBaseUser, PermissionsMixin):
    """
    Custom user model that uses voter_id as the unique identifier.
    This fulfills the requirement for users to register and log in. [cite: 14]
    """
    voter_id = models.CharField(max_length=20, unique=True)
    name = models.CharField(max_length=150)
    is_active = models.BooleanField(default=True)
    is_staff = models.BooleanField(default=False)

    objects = CustomUserManager()

    USERNAME_FIELD = 'voter_id'
    REQUIRED_FIELDS = ['name']

    def __str__(self):
        return self.voter_id

# --- Election, Candidate, and Vote Models ---

class Election(models.Model):
    """
    Represents an election event. [cite: 11]
    """
    title = models.CharField(max_length=200)
    start_date = models.DateTimeField()
    end_date = models.DateTimeField()

    def __str__(self):
        return self.title

class Candidate(models.Model):
    """
    Represents a candidate in an election. The admin can add these. [cite: 12, 23]
    """
    election = models.ForeignKey(Election, on_delete=models.CASCADE, related_name='candidates')
    name = models.CharField(max_length=100)
    # Optional: Link to a user profile if candidates must be registered users.
    # user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"{self.name} ({self.election.title})"

class Vote(models.Model):
    """
    Represents a single vote cast by a user in an election.
    """
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    election = models.ForeignKey(Election, on_delete=models.CASCADE)
    candidate = models.ForeignKey(Candidate, on_delete=models.CASCADE)
    voted_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        # This constraint ensures a user can only cast one vote per election.
        unique_together = ('user', 'election')