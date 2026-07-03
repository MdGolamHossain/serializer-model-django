from rest_framework import serializers
from watchlist_app.models import WatchList, StreamPlatform, Review



"""
#Validators
def description_length(value):
    if len(value) < 8:
        raise serializers.ValidationError("Descriptoion to short!")

class MovieSerilizer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    name = serializers.CharField()
    description = serializers.CharField(validators=[description_length])
    active = serializers.BooleanField()
    
    
    def create(self, validated_data):
        return Movie.objects.create(**validated_data)
    
    
    
    def update(self, instance, validated_data):
        instance.name = validated_data.get('name', instance.name)
        instance.description = validated_data.get('description', instance.description)
        instance.active = validated_data.get('active', instance.active)
        instance.save()
        return instance
    
    # Filde level validation
    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is to short!")
        else:
            return value
        
    #Object-level validation
    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError("Title and Description should be different!")
        else:
            return data   
"""       
    
    
"""
# ModelSerializer
class MovieSerilizer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = "__all__" # all filed asbe..
        #fields = ['id', 'name'] # je filed lagbe sudu sei filed dilei hobe
        #exclude = ['active'] # doro amar kache 20 ta cloumn ache tar modde 19 ta dekhbo jeta dekhbo na seta exclude er modde dilei hobe
        
        
        
        
        # Filde level validation
    def validate_name(self, value):
        if len(value) < 2:
            raise serializers.ValidationError("Name is to short!")
        else:
            return value
        
        
        
    #Object-level validation
    def validate(self, data):
        if data['name'] == data['description']:
            raise serializers.ValidationError("Title and Description should be different!")
        else:
            return data  

"""

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        #fields = "__all__"
        exclude = ('watchlist' ,)
    



    
class WatchListSerilizer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    
    
    len_name = serializers.SerializerMethodField() # akta cloumn ke dorte hobe jebabe
    class Meta:
        model = WatchList
        fields = "__all__" # all filed asbe..
        #fields = ['id', 'name'] # je filed lagbe sudu sei filed dilei hobe
        #exclude = ['active'] # doro amar kache 20 ta cloumn ache tar modde 19 ta dekhbo jeta dekhbo na seta exclude er modde dilei hobe
        
        
        
    def get_len_name(self, object):
        return len(object.title)
        
        # Filde level validation
    



class StreamPlatformSerializer(serializers.ModelSerializer):
    watchlist = WatchListSerilizer(many=True, read_only=True)
    #watchlist = serializers.PrimaryKeyRelatedField(many=True, read_only=True)
    """ 
    watchlist = serializers.HyperlinkedRelatedField(
        many=True,
        read_only=True,
        view_name='stream-detail'
    )
    """
    class Meta:
        model = StreamPlatform
        fields = "__all__"