import time
import random
from curl_cffi import requests
from util import Util

config = Util.get_config()

SOLVER_KEY = config["solverKey"]
PUBLIC_KEY = config["publicKey"]

def get_token(roblox_session: requests.Session, blob, proxy, cookies):
    payload = {
        "api_key": SOLVER_KEY,
        "proxy": proxy,
        "blob_exchange": blob,
        "public_key": PUBLIC_KEY,
        "cookies": cookies,
        "offset": "-60", # If you think you can get the offset better than the solver there u go | -60, -120, etc
    }

    response = requests.post(
        "https://api.devioussolver.com/solve",
        json=payload,
        timeout=120
    )

    solution = response.json()
    return solution.get("token")