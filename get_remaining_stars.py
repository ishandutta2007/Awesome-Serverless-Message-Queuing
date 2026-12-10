import requests

repos = [
    'cloudamqp/lavinmq',
    'apache/airflow',
    'upstash/qstash',
    'withq/qstash',
    'confluentinc/confluent-kafka',
    'solaceproducts/solace-pubsub-standard',
    'valkey-io/valkey'
]

for repo in repos:
    url = f'https://api.github.com/repos/{repo}'
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        print(f'{repo}: {data["stargazers_count"]} stars')
    else:
        print(f'{repo}: Error {r.status_code}')