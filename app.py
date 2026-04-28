from flask import Flask
import redis
import os


app = Flask(__name__)

redis_client = redis.Redis(
    host=os.getenv('REDIS_HOST', 'localhost'),
    port=os.getenv('REDIS_PORT', 6379),
    decode_responses=True
)

@app.route('/')
def home():
    visits = redis_client.incr('visits')
    return f'Hello, Docker! You are visitor number {visits}!'

@app.route('/health')
def health():
    try:
        redis_client.ping()
        return {'status': 'healthy', 'redis': 'connected'}, 200
    except:
        return {'status': 'unhealthy', 'redis': 'disconnected'}, 500

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
