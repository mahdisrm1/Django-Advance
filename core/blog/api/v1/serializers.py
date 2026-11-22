from rest_framework import serializers
from ...models import Post,Category

# class serialaizerpost(serializers.Serializer):
#     title = serializers.CharField(max_length=200)

class serialaizerpost(serializers.ModelSerializer):
    #content = serializers.ReadOnlyField()
    #content = serializers.CharField(read_only =True )
    class Meta:
        model = Post
        fields = ["id","title","content","author","status","category","image","pubished_date"]
        read_only_fields = ["content"]
class serializerCategory(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id","name"]