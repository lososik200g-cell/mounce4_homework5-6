from django import forms
from .models import Post, Category

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'description', 'image']

    # Валидация на 50 символов для поля описания
    def clean_description(self):
        description = self.cleaned_data.get('description')
        if description and len(description) < 50:
            raise forms.ValidationError("Текст публикации должен содержать не менее 50 символов!")
        return description

class CategoryForm(forms.ModelForm):
    class Meta:
        model = Category
        fields = ['title']