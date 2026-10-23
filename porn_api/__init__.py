"""Python client for the Porn API on RapidAPI: free XXX video search with a permanent embed player per video.

    from porn_api import PornAPI
    api = PornAPI("YOUR_RAPIDAPI_KEY")
    for v in api.search(query="blonde", per_page=5)["results"]:
        print(v["title"], v["embed"]["url"])

Get a free key: https://rapidapi.com/Pornalizer/api/porn-api8
"""
import json
import urllib.error
import urllib.parse
import urllib.request

__version__ = "1.0.0"
HOST = "porn-api8.p.rapidapi.com"
LISTS = ("tags", "categories", "performers", "studios")


class PornAPIError(Exception):
    """Raised for a non-2xx answer; .status is the HTTP code, .param the parameter at fault (if any)."""

    def __init__(self, status, message, param=None):
        super().__init__(f"{status}: {message}")
        self.status, self.message, self.param = status, message, param


class PornAPI:
    def __init__(self, key, host=HOST, timeout=30):
        self.key, self.host, self.timeout = key, host, timeout

    def _get(self, path, **params):
        q = urllib.parse.urlencode({k: v for k, v in params.items() if v is not None})
        req = urllib.request.Request(f"https://{self.host}/{path}" + (f"?{q}" if q else ""),
                                     headers={"X-RapidAPI-Key": self.key, "X-RapidAPI-Host": self.host,
                                              "User-Agent": f"porn-api-python/{__version__}"})
        try:
            with urllib.request.urlopen(req, timeout=self.timeout) as r:
                return json.load(r)
        except urllib.error.HTTPError as e:
            try:
                err = json.load(e).get("error") or {}
            except ValueError:
                err = {}
            raise PornAPIError(e.code, err.get("message") or e.reason, err.get("param")) from None

    def search(self, query=None, orientation=None, content_type=None, tags=None, categories=None, performers=None,
               studios=None, min_duration=None, max_duration=None, sort=None, page=None, per_page=None):
        """Search the catalogue. tags/categories/performers/studios: slug or list of slugs (any of them).
        orientation: all | straight | gay | trans | bi. sort: newest | oldest | popular | longest | shortest."""
        j = lambda x: ",".join(x) if isinstance(x, (list, tuple)) else x
        return self._get("search", query=query, orientation=orientation, content_type=content_type, tags=j(tags),
                         categories=j(categories), performers=j(performers), studios=j(studios),
                         min_duration=min_duration, max_duration=max_duration, sort=sort, page=page, per_page=per_page)

    def video(self, video_id):
        return self._get(f"videos/{int(video_id)}")

    def related(self, video_id, limit=None):
        return self._get(f"videos/{int(video_id)}/related", limit=limit)

    def random(self, count=None, **filters):
        """1-10 random videos; takes the same filters as search()."""
        return self._get("videos/random", count=count, **filters)

    def list(self, kind, query=None, sort=None, page=None, per_page=None):
        if kind not in LISTS:
            raise ValueError(f"kind must be one of {LISTS}")
        return self._get(kind, query=query, sort=sort, page=page, per_page=per_page)
