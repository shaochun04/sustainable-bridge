from django import forms

from .models import IssueReport


class IssueReportForm(forms.ModelForm):
    class Meta:
        model = IssueReport
        fields = ("loan", "issue_type", "description", "image")

    def __init__(self, *args, user=None, **kwargs):
        super().__init__(*args, **kwargs)
        if user:
            self.fields["loan"].queryset = self.fields["loan"].queryset.filter(borrower=user)

