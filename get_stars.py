import requests

repos = [
    'rabbitmq/rabbitmq-server',
    'redis/redis',
    'apache/kafka',
    'nats-io/nats-server',
    'lavinmq/lavinmq',
    'apache/activemq-artemis'
]

for repo in repos:
    url = f'https://api.github.com/repos/{repo}'
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        print(f'{repo}: {data["stargazers_count"]} stars')
    else:
        print(f'{repo}: Error {r.status_code}')