from rest_framework import serializers
from ...models import Post,Category
from accounts.models import Profile
# class serialaizerpost(serializers.Serializer):
#     title = serializers.CharField(max_length=200)
class serializerCategory(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id","name"]

class serialaizerpost(serializers.ModelSerializer):
    #content = serializers.ReadOnlyField()
    #content = serializers.CharField(read_only =True )
    snippet  = serializers.CharField(source ='get_snippet',read_only=True)
    url = serializers.URLField(source = "get_absolute__api_url",read_only=True)
    absolute_url = serializers.SerializerMethodField()
    #category = serializers.SlugRelatedField( many=False,slug_field='name',queryset =Category.objects.all())
    def get_absolute_url(self, obj):
                request = self.context.get("request")
                return request.build_absolute_uri(obj.pk)
    def to_representation(self, instance):
        ret= super().to_representation(instance)
        request = self.context.get('request')
        if request.parser_context.get('kwargs').get('pk'):
            ret.pop("url",None)
            ret.pop("snippet",None)
        else:
            ret.pop('content',None)
            ret.pop("absolute_url",None)

        ret["category"] = serializerCategory(instance.category,context = {"requests":request}).data
        return ret
    def create(self, validated_data):
        validated_data["author"] = Profile.objects.get(User__id = self.context.get("request").user.id)
        return super().create(validated_data)
    class Meta:
        model = Post
        fields = ["id","title","content","snippet","author","status","url","absolute_url","category","image","pubished_date"]
        read_only_fields = ["author"]
