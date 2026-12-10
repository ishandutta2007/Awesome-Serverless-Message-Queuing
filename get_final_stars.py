import requests

repos = [
    'upstash/qstash',
    'upstash/redis',
    'confluentinc/confluent-kafka-python',
    'solace/solace-pubsub-standard',
    'cloudflare/workers-queue',
    'temporalio/temporal'
]

for repo in repos:
    url = f'https://api.github.com/repos/{repo}'
    r = requests.get(url)
    if r.status_code == 200:
        data = r.json()
        print(f'{repo}: {data["stargazers_count"]} stars')
    else:
        print(f'{repo}: Error {r.status_code}')