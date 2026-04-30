from rest_framework import serializers
from .models import Category, Movie, Tag, Director, Actor, Comment

# ==========================================
# 1. 评论序列化器 (核心：递归树状结构)
# ==========================================
class CommentSerializer(serializers.ModelSerializer):
    # read_only 字段，由后端自动处理
    username = serializers.CharField(source='user.username', read_only=True)
    created_at = serializers.DateTimeField(format="%Y-%m-%d %H:%M", read_only=True)
    parent_username = serializers.CharField(source="parent.user.username", read_only=True)
    
    # 🚀 树状结构核心：定义子评论字段
    # 使用 SerializerMethodField 来手动控制子评论的加载
    replies = serializers.SerializerMethodField()

    class Meta:
        model = Comment
        fields = [
            'id', 
            'movie', 
            'username', 
            'parent_username', 
            'content', 
            'created_at', 
            'parent',
            'replies'  # 👈 必须包含这个递归字段
        ]

    # 🔥 核心逻辑：获取当前评论的所有子评论
    def get_replies(self, obj):
        # 这里的 obj 是当前的评论对象
        # 我们寻找所有 parent 等于当前 obj 的评论
        child_comments = obj.replies.all() # 这里的 .replies 是 models 里的 related_name
        if child_comments.exists():
            # 递归调用自身，将子评论也序列化
            return CommentSerializer(child_comments, many=True).data
        return []

    # 🔥 敏感词拦截钩子
    def validate_content(self, value):
        FORBIDDEN_WORDS = ['垃圾', '骗子', '加微信', '反动', '刷单']
        for word in FORBIDDEN_WORDS:
            if word in value:
                raise serializers.ValidationError(f"内容包含违规词汇，请文明发言")
        return value


# ==========================================
# 2. 基础信息序列化器
# ==========================================
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ['id', 'name']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class DirectorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Director
        fields = '__all__'

class ActorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Actor
        fields = '__all__'


# ==========================================
# 3. 电影序列化器 (整合树状评论)
# ==========================================
class MovieSerializer(serializers.ModelSerializer):
    # 详情嵌套
    category_detail = CategorySerializer(source='category', read_only=True)
    
    # 导演信息自定义拼接
    director_info = serializers.SerializerMethodField()
    
    # 🚀 树状结构核心：重写 comments 字段
    # 我们不能直接关联所有评论，否则会变成扁平列表
    comments = serializers.SerializerMethodField()

    # 标签与演员的 Slug 处理
    tags = serializers.SlugRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        slug_field='name'
    )
    actor_list = serializers.SlugRelatedField(
        many=True,
        queryset=Actor.objects.all(),
        slug_field='name',
        source='actors'
    )

    class Meta:
        model = Movie
        fields = [
            'id', 'title', 'director', 'director_info', 'category', 
            'tags', 'actors', 'actor_list', 'category_detail', 
            'rating', 'cover', 'summary', 'likes', 'comments', 'created_at'
        ]

    # 🔥 核心逻辑：只给前端返回“根评论”
    def get_comments(self, obj):
        # 只筛选没有父级（parent 为空）的评论作为树的起点
        root_comments = obj.comments.filter(parent=None).order_by('-created_at')
        return CommentSerializer(root_comments, many=True).data

    def get_director_info(self, obj):
        if obj.director:
            return f"{obj.director.name} ({obj.director.country})"
        return "未知导演"