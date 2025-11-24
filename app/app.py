from flask import Flask, jsonify
from prometheus_client import Counter, Histogram, generate_latest, CONTENT_TYPE_LATEST
import time

app = Flask(__name__)

REQUEST_COUNT = Counter(
    "demo_request_count",
    "Total number of requests",
    ["method", "endpoint"]
)

REQUEST_LATENCY = Histogram(
    "demo_request_latency_seconds",
    "Request latency in seconds",
    ["endpoint"]
)


@app.route("/")
def index():
    start_time = time.time()

    response = jsonify(message="Hello from Flask app with Prometheus metrics!")

    latency = time.time() - start_time
    REQUEST_COUNT.labels(method="GET", endpoint="/").inc()
    REQUEST_LATENCY.labels(endpoint="/").observe(latency)

    return response


@app.route("/health")
def health():
    return "OK", 200


@app.route("/metrics")
def metrics():
    return generate_latest(), 200, {"Content-Type": CONTENT_TYPE_LATEST}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
