import redis
import time

r = redis.Redis(host="redis", port=6379)

while True:
    contador = r.incr("visitas")
    print(f"Esta app ha sido consultada {contador} veces.")
    time.sleep(5)
