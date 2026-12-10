import requests

repos = [
    'lavinmq/lavinmq',
    'lavinmq/liva',
    'inngest/inngest',
    'triggerdotdev/trigger.dev',
    'temporalio/temporal',
    'apache/pulsar',
    'apache/rocketmq',
    'zeebe-io/zeebe',
    'hstreamdb/hstream',
    'emqx/emqx',
    'rabbitmq/rabbitmq-server',
    'redis/redis',
    'apache/kafka',
    'nats-io/nats-server',
    'apache/activemq-artemis',
    'knative/eventing',
    'dagster-io/dagster',
    'prefecthq/prefect',
    'airflow/apache-airflow',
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