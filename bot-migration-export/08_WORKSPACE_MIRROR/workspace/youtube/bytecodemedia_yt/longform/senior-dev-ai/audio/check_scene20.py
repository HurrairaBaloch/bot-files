
import requests
from requests.adapters import HTTPAdapter
from urllib3.util import Retry

s = requests.Session()
retry = Retry(total=3, backoff_factor=0.5,
              status_forcelist=[502, 503, 504])
s.mount("https://", HTTPAdapter(max_retries=retry))
print(s.adapters["https://"].max_retries.total)
