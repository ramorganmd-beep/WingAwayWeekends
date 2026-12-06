"""Small helpers shared by the seaplane-destination guide builders (December 2026)."""
from urllib.parse import quote


def gmap(q):
    """Google Maps search link, used when a business's own site blocks the link checker."""
    return 'https://www.google.com/maps/search/?api=1&query=' + quote(q)
