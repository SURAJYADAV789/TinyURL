from django.shortcuts import render, redirect
from django.core.cache import cache
from django.http import Http404

from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from .models import *
from .rate_limit import *
from .utils import *

# Create your views here.

CACHE_TTL = 60 * 60 * 24   # hours

class CreateShortURL(APIView):
    def post(self, request):
        ip = request.META.get('REMOTE_ADDR')

        if is_rate_limited(ip):
            return Response(
                {'error': 'Too many requests'},
                status=status.HTTP_429_TOO_MANY_REQUESTS
            )
        
        long_url = request.data.get('long_url')
        if not long_url:
            return Response(
                {'error': 'long_url is requird'},
                status=status.HTTP_404_NOT_FOUND
            )
        
        # create db row to get ID

        obj = ShortURL.objects.create(
            long_url=long_url,
            short_url='temp'
        )

        short_url = encode_base62(obj.id)
        obj.short_url = short_url
        obj.save()

        cache.set(short_url, long_url, CACHE_TTL)

        return Response(
            {'short_url': f'http://localhost:8000/{short_url}'},
            status=status.HTTP_201_CREATED
        )
    

def redirect_short_url(requests, short_url):
    # cache lookup
    long_url = cache.get(short_url)

    if long_url:
        return redirect(long_url, permanent=True)
    

    # db lookup
    try:
        obj = ShortURL.objects.get(short_url=short_url)
    except ShortURL.DoesNotExist:
        raise Http404('URL not found')
    
    # cache set
    cache.set(short_url, obj.long_url, CACHE_TTL)

    return redirect(obj.long_url, permanent=True)