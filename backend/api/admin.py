from django.contrib import admin
from .models import Salon, TimeSlot, Client, Person, Comment, Post

admin.site.register(Salon)
admin.site.register(TimeSlot)
admin.site.register(Client)
admin.site.register(Person)
admin.site.register(Comment)
admin.site.register(Post)