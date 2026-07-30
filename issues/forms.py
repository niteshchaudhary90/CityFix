from django import forms
from .models import Issue, Category


class IssueForm(forms.ModelForm):

    class Meta:
        model = Issue
        fields = [
            'title',
            'category',
            'description',
            'photo',
            'latitude',
            'longitude',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        # ── Title ──
        self.fields['title'].widget.attrs.update({
            'class': 'form-control',
            'placeholder': 'e.g. Big pothole on main road',
            'maxlength': '200',
        })

        # ── Category ──
        self.fields['category'].widget.attrs.update({
            'class': 'form-select',
        })
        self.fields['category'].empty_label = 'Select a category...'

        # ── Description ──
        self.fields['description'].widget = forms.Textarea(attrs={
            'class': 'form-control',
            'placeholder': 'Describe the problem in detail...',
            'rows': 4,
        })

        # ── Photo ──
        self.fields['photo'].widget.attrs.update({
            'class': 'form-control',
            'accept': 'image/*',
        })
        self.fields['photo'].required = False

        # ── Location (hidden fields) ──
        self.fields['latitude'].widget = forms.HiddenInput()
        self.fields['longitude'].widget = forms.HiddenInput()
        self.fields['latitude'].required = False
        self.fields['longitude'].required = False

    def clean_title(self):
        title = self.cleaned_data.get('title')
        if len(title) < 5:
            raise forms.ValidationError(
                '❌ Title must be at least 5 characters!'
            )
        return title

    def clean_description(self):
        description = self.cleaned_data.get('description')
        if len(description) < 20:
            raise forms.ValidationError(
                '❌ Description must be at least 20 characters! Be more specific.'
            )
        return description