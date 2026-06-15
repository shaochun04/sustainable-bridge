from django import forms

from .models import Book, BookCopy, ConditionPhoto


class BookCopyForm(forms.ModelForm):
    isbn = forms.CharField(label="ISBN", max_length=20)
    title = forms.CharField(label="書名", max_length=200)
    author = forms.CharField(label="作者", max_length=150)
    publisher = forms.CharField(label="出版社", max_length=150, required=False)
    edition = forms.CharField(label="版本", max_length=50, required=False)
    category = forms.ModelChoiceField(label="分類", queryset=Book._meta.get_field("category").remote_field.model.objects.all())

    class Meta:
        model = BookCopy
        fields = ("isbn", "title", "author", "publisher", "edition", "category", "course", "condition_description", "cover", "status")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            for field in ("isbn", "title", "author", "publisher", "edition", "category"):
                self.fields[field].initial = getattr(self.instance.book, field)

    def save(self, owner=None, commit=True):
        isbn = self.cleaned_data["isbn"]
        defaults = {key: self.cleaned_data[key] for key in ("title", "author", "publisher", "edition", "category")}
        book, _ = Book.objects.update_or_create(isbn=isbn, defaults=defaults)
        copy = super().save(commit=False)
        copy.book = book
        if owner is not None:
            copy.owner = owner
        if commit:
            copy.save()
        return copy


class ConditionPhotoForm(forms.ModelForm):
    class Meta:
        model = ConditionPhoto
        fields = ("image", "caption")

