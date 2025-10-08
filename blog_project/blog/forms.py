from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Post, Profile, Comment


class SignUpForm(UserCreationForm):
    username = forms.CharField(
        max_length=150,
        label="Username",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your username'})
    )
    email = forms.EmailField(
        required=True,
        label="Email",
        widget=forms.EmailInput(attrs={'placeholder': 'Enter your email'})
    )
    first_name = forms.CharField(
        max_length=100,
        required=False,
        label="First Name",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your first name'})
    )
    last_name = forms.CharField(
        max_length=100,
        required=False,
        label="Last Name",
        widget=forms.TextInput(attrs={'placeholder': 'Enter your last name'})
    )
    bio = forms.CharField(
        required=False,
        label="Bio",
        widget=forms.Textarea(attrs={'placeholder': 'Write something about yourself...'})
    )
    profile_picture = forms.ImageField(
        required=False,
        label="Profile Picture"
    )

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2', 'first_name', 'last_name']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.first_name = self.cleaned_data.get('first_name')
        user.last_name = self.cleaned_data.get('last_name')
        user.email = self.cleaned_data.get('email')
        if commit:
            user.save()
            # create or update Profile
            profile, created = Profile.objects.get_or_create(user=user)
            profile.bio = self.cleaned_data.get('bio')
            if self.cleaned_data.get('profile_picture'):
                profile.profile_picture = self.cleaned_data.get('profile_picture')
            profile.save()
        return user
    

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content', 'category']


# ✅ New Comment Form
class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['text']
        widgets = {
            'text': forms.Textarea(attrs={
                'placeholder': 'Write a comment...',
                'rows': 3,
                'class': 'form-control'
            }),
        }
