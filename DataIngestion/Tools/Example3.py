#Example 3: Kafka (Real-Time Example)

# Pseudo-code only (requires Kafka setup)
from kafka import KafkaProducer
producer = KafkaProducer(bootstrap_servers="localhost:9092")
producer.send("test", b"Hello Kafka")
