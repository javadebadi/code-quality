from django import forms


class MemberForm(forms.Form):
    name = forms.CharField()
    language = forms.ChoiceField(
        choices=[("en", "English"), ("fa", "فارسی"), ("de", "Deutsch"), ("tr", "Türkçe")]
    )
