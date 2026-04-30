from rest_framework import viewsets, filters, permissions
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.authtoken.views import ObtainAuthToken
from rest_framework.authtoken.models import Token
from rest_framework.throttling import ScopedRateThrottle
from django.db.models import Count, Avg

from .models import Movie, Category, Tag, Director, Actor, Comment, Rating
from .serializers import (
    MovieSerializer, CategorySerializer, DirectorSerializer, 
    ActorSerializer, CommentSerializer
)
from .permissions import IsAdminOrReadOnly
from .filters import MovieFilter # 确保你已经创建了这个文件
from django_filters.rest_framework import DjangoFilterBackend
from django.http import StreamingHttpResponse
from openpyxl import Workbook
from rest_framework.decorators import action
import io

class MovieViewSet(viewsets.ModelViewSet):
    """
    电影资产管理核心视图集
    """
    queryset = Movie.objects.all()
    serializer_class = MovieSerializer
    permission_classes = [IsAdminOrReadOnly]
    throttle_scope = 'movie_default'

    # 1. 【核心修复】移除 filters.SearchFilter，只保留以下两个
    # 所有的搜索、分类、评分过滤全部交给 MovieFilter 处理
    filter_backends = [DjangoFilterBackend, filters.OrderingFilter]
    filterset_class = MovieFilter
    
    # 2. 排序配置 (对应前端 filterParams.ordering)
    ordering_fields = ['rating', 'created_at', 'likes']
    ordering = ['-created_at'] # 默认按创建时间倒序

    def get_queryset(self):
        """
        仅负责数据库查询优化，不负责过滤逻辑
        """
        return (
            Movie.objects
            .select_related('director', 'category')
            .prefetch_related(
                'tags', 
                'actors', 
                'comments', 
                'comments__user' # 优化评论人名字显示的 N+1 问题
            )
        )

    @action(detail=True, methods=["post"], permission_classes=[permissions.IsAuthenticated])
    def like(self, request, pk=None):
        movie = self.get_object()
        movie.likes += 1
        movie.save(update_fields=['likes']) # 性能优化：只更新点赞字段
        return Response({'status': '点赞成功', 'likes': movie.likes})

    @action(detail=True, methods=['post'], permission_classes=[permissions.IsAuthenticated])
    def rate(self, request, pk=None):
        movie = self.get_object()
        score_raw = request.data.get('score')
        
        # 3. 健壮性增强：处理非法输入
        try:
            score = int(score_raw)
            if not (1 <= score <= 10):
                raise ValueError
        except (TypeError, ValueError):
            return Response({'error': '评分必须是1-10之间的整数'}, status=400)

        # 4. 自动计算并同步
        Rating.objects.update_or_create(
            movie=movie, 
            user=request.user,
            defaults={'score': score}
        )
        avg_rating = movie.ratings.aggregate(Avg('score'))['score__avg']
        movie.rating = round(avg_rating or 0, 1)
        movie.save(update_fields=['rating'])

        return Response({'status': '评分成功', 'new_rating': movie.rating})
    
    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated]) # 先放宽到登录即可
    def export_excel(self, request):
        try:
            # 1. 获取过滤后的数据
            queryset = self.filter_queryset(self.get_queryset())
            
            # 2. 创建 Excel
            wb = Workbook()
            ws = wb.active
            ws.title = "Assets"
            ws.append(['标题', '评分', '点赞'])
            
            for m in queryset:
                ws.append([m.title, m.rating, m.likes])
            
            # 3. 准备流
            buffer = io.BytesIO()
            wb.save(buffer)
            buffer.seek(0)
            
            # 4. 返回响应
            response = StreamingHttpResponse(
                buffer,
                content_type='application/vnd.openxmlformats-officedocument.spreadsheetml.sheet'
            )
            response['Content-Disposition'] = 'attachment; filename="report.xlsx"'
            return response
            
        except Exception as e:
            # 如果后端崩了，至少能看到报错信息
            return Response({'error': str(e)}, status=500)
        
class CategoryViewSet(viewsets.ModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

    @action(detail=False, methods=['get'], permission_classes=[permissions.IsAuthenticated])
    def stats(self, request):
        # 5. 统计接口不需要分页，直接返回
        queryset = Category.objects.annotate(
            movie_count=Count('movies'),
            avg_rating=Avg('movies__rating')
        ).values('name', 'movie_count', 'avg_rating')
        return Response(list(queryset))


class CommentViewSet(viewsets.ModelViewSet):
    queryset = Comment.objects.all()
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_create(self, serializer):
        # 6. 自动绑定当前登录用户
        serializer.save(user=self.request.user)


class DirectorViewSet(viewsets.ModelViewSet):
    queryset = Director.objects.all()
    serializer_class = DirectorSerializer

    @action(detail=False, methods=['get'])
    def stats(self, request):
        data = Director.objects.annotate(
            movie_count=Count('movies'),
            avg_rating=Avg('movies__rating')
        ).values('name', 'movie_count', 'avg_rating')
        return Response(list(data))


class ActorViewSet(viewsets.ModelViewSet):
    queryset = Actor.objects.all()
    serializer_class = ActorSerializer


class CustomAuthToken(ObtainAuthToken):
    def post(self, request, *args, **kwargs):
        serializer = self.serializer_class(data=request.data, context={'request': request})
        serializer.is_valid(raise_exception=True)
        user = serializer.validated_data['user']
        token, created = Token.objects.get_or_create(user=user)
        return Response({
            'token': token.key,
            'username': user.username,
            'is_staff': user.is_staff
        })