from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator,MaxValueValidator
class Actor(models.Model):
    name = models.CharField(max_length=20,verbose_name="姓名")
    photo = models.ImageField(upload_to='actors/',blank=True,null=True)
    def __str__(self):
        return self.name
class Tag(models.Model):
    name = models.CharField(max_length=200,unique=True)
    def __str__(self):
        return self.name
class Category(models.Model):
    name = models.CharField(max_length=100,verbose_name="分类名称")
    class Meta:
        verbose_name_plural ="分类管理"
    def __str__(self):
        return self.name
class Director(models.Model):
    name = models.CharField(max_length=100,verbose_name="导演名称")
    bio  = models.TextField(blank=True, verbose_name="个人简介")
    country = models.CharField(max_length=50, blank=True, default="中国", verbose_name="国籍")
    def __str__(self):
        return self.name
class Movie(models.Model):
    title = models.CharField(max_length=100,verbose_name="电影名称")
    category = models.ForeignKey(Category,on_delete=models.CASCADE,related_name="movies")
    rating = models.FloatField(default=0.0, verbose_name="评分")
    cover = models.ImageField(upload_to='covers/', null=True, blank=True)
    summary = models.TextField(blank=True, verbose_name="简介")
    created_at = models.DateTimeField(auto_now_add=True)
    tags = models.ManyToManyField(Tag,blank=True,related_name="movies")
    director = models.ForeignKey(Director,on_delete=models.SET_NULL,null=True, related_name='movies')
    actors = models.ManyToManyField(Actor,blank=True,related_name="movies",verbose_name="领衔主演")
    likes = models.PositiveIntegerField(default=0,verbose_name="点赞数")
    def __str__(self):
        return self.title

class Comment(models.Model):
    movie = models.ForeignKey(Movie,related_name="comments",on_delete=models.CASCADE)
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    content = models.TextField(verbose_name="评论内容")
    created_at = models.DateTimeField(auto_now_add=True,verbose_name="发布时间")
    # 核心改动：self 代表关联自己
    # null=True 表示一级评论（没有父级）
    # related_name='replies' 方便以后通过父评论找子评论
    parent = models.ForeignKey(
        'self',
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="replies"
    )
    class Meta : 
        ordering = ['parent_id', 'created_at'] # 最新评论排在前面
    def __str__(self):
        return f"{self.user.username} 对 {self.movie.title} 的评论"

class Rating(models.Model):
    movie = models.ForeignKey(Movie,on_delete=models.CASCADE,related_name="ratings")
    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE)
    score = models.IntegerField(
        validators=[MinValueValidator(1),MaxValueValidator(10)],
        verbose_name="评分"
    )
    created_at = models.DateTimeField(auto_now=True)
    class Meta:
        unique_together = ('movie','user')
    def __str__(self):
        return f"{self.user.username} 给 {self.movie.title} 打了 {self.score} 分"