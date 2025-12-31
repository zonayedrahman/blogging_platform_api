# serializers.py
from rest_framework import serializers
from blog_post.models import Post, Category, Tag

class PostSerializer(serializers.ModelSerializer):
    category = serializers.CharField(write_only=True)
    tags = serializers.ListField(
        child=serializers.CharField(),
        write_only=True
    )

    class Meta:
        model = Post
        fields = ["id", "title", "content", "category", "tags", "created_at"]

    def create(self, validated_data):
        # Handle category
        category_name = validated_data.pop("category", None)
        category = None
        if category_name:
            category, _ = Category.objects.get_or_create(name=category_name)

        # Handle tags
        tag_names = validated_data.pop("tags", [])
        post = Post.objects.create(category=category, **validated_data)

        for name in tag_names:
            tag, _ = Tag.objects.get_or_create(name=name)
            post.tags.add(tag)

        return post

    def to_representation(self, instance):
        """Customize output to show category and tags as strings / lists"""
        rep = super().to_representation(instance)
        rep["category"] = instance.category.name if instance.category else None
        rep["tags"] = [tag.name for tag in instance.tags.all()]
        return rep
