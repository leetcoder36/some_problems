from kafka import KafkaConsumer

consumer = KafkaConsumer('quickstart-events',
                         bootstrap_servers=['localhost:9092'],
                         api_version="2.X.X")

for message in consumer:
    print(f"received message: {message.value}")




