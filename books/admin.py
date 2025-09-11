from django.contrib import admin
from .models import Book


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display =  ("title",
                      "author", 
                      "genre", 
                      "publisher", 
                      "isbn", 
                      "publication_date")
    
    def save_model(self, request, obj, form, change):
        if not change:
            obj.blogger = request.user
        super().save_model(request, obj, form, change)




