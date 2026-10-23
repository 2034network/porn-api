"""Post a random video link to a Telegram channel (cron it). Needs: RAPIDAPI_KEY, TG_TOKEN, TG_CHAT."""
import json, os, urllib.parse, urllib.request
from porn_api import PornAPI

v = PornAPI(os.environ["RAPIDAPI_KEY"]).random(orientation=os.environ.get("ORIENTATION", "all"))["results"][0]
text = f"{v['title']} ({v['duration']})\n{v['embed']['url']}"
data = urllib.parse.urlencode({"chat_id": os.environ["TG_CHAT"], "text": text}).encode()
urllib.request.urlopen(f"https://api.telegram.org/bot{os.environ['TG_TOKEN']}/sendMessage", data)
print("posted", v["id"])
