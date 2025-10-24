from flask import Flask, request
import logging

logger = logging.getLogger(__name__)
logging.basicConfig(
    # filename='server.log',
    encoding='utf-8',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)

app = Flask(__name__)

@app.route('/')
def hello():
    name = request.args.get('name')
    print(f"[INFO] Handling request to '/' with name={name}")
    return f"Hello {name}" if name else "Hello World"

@app.route('/healthz')
def healthz():
    logging.info("Health check requested at /healthz")
    return "OK", 200

if __name__ == '__main__':
    print("[INFO] Starting server...")
    app.run(host='0.0.0.0', port=8888)
    print("[INFO] Server started on port {port}")




