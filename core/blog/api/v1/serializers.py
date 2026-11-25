from rest_framework import serializers
from ...models import Post,Category

# class serialaizerpost(serializers.Serializer):
#     title = serializers.CharField(max_length=200)

class serialaizerpost(serializers.ModelSerializer):
    #content = serializers.ReadOnlyField()
    #content = serializers.CharField(read_only =True )
    snippet  = serializers.CharField(source ='get_snippet',read_only=True)
    url = serializers.URLField(source = "get_absolute__api_url",read_only=True)
    absolute_url = serializers.SerializerMethodField()
    category = serializers.SlugRelatedField( many=False,slug_field='name',queryset = Category.objects.all())
    def get_absolute_url(self, obj):
                request = self.context.get("request")
                return request.build_absolute_uri(obj.pk)
    class Meta:
        model = Post
        fields = ["id","title","content","snippet","author","status","url","absolute_url","category","image","pubished_date"]
        #read_only_fields = ["content"]
class serializerCategory(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id","name"]