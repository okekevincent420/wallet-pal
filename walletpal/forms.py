from django import forms
from .models import Expense, Category

class ExpenseForm(forms.ModelForm):
    categories = forms.ModelMultipleChoiceField(
        queryset=Category.objects.all(),
        widget=forms.CheckboxSelectMultiple(attrs={'class': 'category-checkbox'}),
        required=False
    )
    
    new_category = forms.CharField(
        max_length=255, 
        required=False,
        widget=forms.TextInput(attrs={'class': 'new-category-input'})
        )

    class Meta:
        model = Expense
        fields = ['amount', 'description']
        widgets = {
            'amount': forms.TextInput(attrs={'class': 'amount-input'}),
            'description': forms.Textarea(attrs={'class': 'description-textarea'}),
        }  

    def __init__(self, *args, **kwargs):
        super(ExpenseForm, self).__init__(*args, **kwargs)

    def clean(self):
        cleaned_data = super().clean()
        categories = cleaned_data.get('categories')
        new_category = cleaned_data.get('new_category')

        if not categories and not new_category:
            raise forms.ValidationError("Select existing categories or create a new one.")

        return cleaned_data
