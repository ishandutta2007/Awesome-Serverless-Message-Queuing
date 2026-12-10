import requests
import re

query = 'Amazon SQS pricing first 1 million requests free'
url = f'https://html.duckduckgo.com/html/?q={requests.utils.quote(query)}'
headers = {'User-Agent': 'Mozilla/5.0'}
r = requests.get(url, headers=headers)
text = r.text
snippets = re.findall(r'class="result__snippet">(.*?)</a>', text, re.DOTALL)
for s in snippets[:10]:
    clean = re.sub('<[^>]+>', '', s)
    print(clean[:300])
    print('---')