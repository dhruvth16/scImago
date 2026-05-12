import jwt
import time

ACCESS_KEY = "ATQ8YKJY9HEbKPQMNt38yNt9R4YNyYmf"
SECRET_KEY = "3f8MhMQbfDpnhLyRQKK94kNmQL4hEdMM"

payload = {
    "iss": ACCESS_KEY,
    "exp": int(time.time()) + 1800,
    "nbf": int(time.time()) - 5
}

token = jwt.encode(
    payload,
    SECRET_KEY,
    algorithm="HS256"
)

print(token)