from django.urls import path, include
# from watchlist_app.api.views import movie_list, movie_details
from rest_framework.routers import DefaultRouter

from watchlist_app.api.views import (
                                    ReviweListMixins,ReviewDetailMixins,StreamPlatformDetailAV,
                                    WatchListAV, WatchDetailsAV, 
                                    StreamPlatformAV,
                                    ReviewList,ReviewDetail, ReviewCreate, StreamPlatformVS)

""" 
urlpatterns = [
    path('list/', movie_list, name="movie-list" ),
    path('<int:pk>', movie_details, name="movie-detail"),
]

"""

router = DefaultRouter()
router.register('view-set', StreamPlatformVS, basename='streamplatform')


urlpatterns = [
    path('list/', WatchListAV.as_view(), name="movie-list" ),
    path('<int:pk>/', WatchDetailsAV.as_view(), name="movie-detail"),
    path('stream/', StreamPlatformAV.as_view(), name="stream"),
    path('stream/<int:pk>/', StreamPlatformDetailAV.as_view(), name="stream-detail"),
    path('', include(router.urls)),
    
    path('review_mixins/', ReviweListMixins.as_view(), name='review-list-mixins'),
    path('review_mixins/<int:pk>/', ReviewDetailMixins.as_view(), name='review-detail-mixins'),
    
    # path('review/', ReviewList.as_view(), name='review-list'),
    # path('review/<int:pk>/', ReviewDetail.as_view(), name='review-detail')
    path('stream/<int:pk>/review-create/', ReviewCreate.as_view(), name="stream-detail"),
    path('stream/<int:pk>/review/', ReviewList.as_view(), name="stream-detail"),
    path('stream/review/<int:pk>/', ReviewDetail.as_view(), name='revew-detail'),
]