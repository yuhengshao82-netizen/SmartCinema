from django.contrib import admin
from .models import Movie,Category,Tag,Director,Actor
# Register your models here.
# 企业级进阶注册方式（可以让后台界面更漂亮、更好用）：
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id','name')
@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
   list_display = ('title', 'category', 'rating','director' ,'created_at')
   list_filter = ('category',)
   search_fields=('title',"summary")
   filter_horizontal = ('actors', 'tags')
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    # 点击哪些字段可以进入编辑页
    list_display_links = ('id', 'name')
    # 增加搜索功能
    search_fields = ('name',)
@admin.register(Director)
class DirectorClass(admin.ModelAdmin):
    list_display = ('id', 'name')
@admin.register(Actor)
class ActorClass(admin.ModelAdmin):
    list_display = ('id', 'name')  # 在列表页显示 ID 和 姓名
    search_fields = ('name',)      # 增加搜索功能