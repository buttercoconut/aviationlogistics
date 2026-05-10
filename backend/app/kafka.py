"""Kafka producer helper.

The producer is created lazily and reused across requests.
"""

from kafka import KafkaProducer
import json

# In a real project this would be configurable
KAFKA_BOOTSTRAP_SERVERS = ["localhost:9092"]
KAFKA_TOPIC = "shipment_status_updates"

producer = KafkaProducer(
    bootstrap_servers=KAFKA_BOOTSTRAP_SERVERS,
    value_serializer=lambda v: json.dumps(v).encode("utf-8"),
)

# Helper to send a message

def send_status_update(shipment_id: int, status: str, tracking_number: str):
    payload = {
        "shipment_id": shipment_id,
        "tracking_number": tracking_number,
        "status": status,
        "timestamp": "${timestamp}",  # placeholder; real timestamp can be added by consumer
    }
    producer.send(KAFKA_TOPIC, payload)
    producer.flush()
