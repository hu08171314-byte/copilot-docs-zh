# 处理 API 速率限制

Copilot Chat 通过建议检测 API 速率限制并实现重试逻辑的代码，可以帮助处理 API 速率限制。

向 API 发出请求时，通常会遇到速率限制的情况，即限制你在特定时间段内可以进行的调用次数。
GitHub Copilot Chat 通过建议代码检测速率限制响应并在延迟后自动重试请求，可帮助你处理这些限制。

## 示例方案

以下 Python 代码从外部 API 提取天气数据。 如果 API 存在速率限制，那么当超出限制时，请求可能会失败，而你的应用可能需要通过实现重试逻辑来妥善处理这些响应。

```python id=rate-limit-example
from flask import Flask, request
import requests

app = Flask(__name__)

WEATHER_API_URL = "https://api.example.com/weather"

@app.route('/get_weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    # Simulate an API request to the external weather service
    response = requests.get(WEATHER_API_URL, params={"city": city})
    weather_data = response.json()

    return weather_data
```

## 示例提示

```copilot copy prompt ref=rate-limit-example
How can I handle API rate limits within get_weather().
```

## 示例响应

> [!NOTE] 以下响应是示例。 Copilot Chat 的回答是不确定的，因此你可能会得到与这里所显示的不同的回答。

Copilot 可能会建议使用指数退避实现重试机制的代码，以限制重试尝试的频率。

例如：

```python
import requests
from flask import Flask, request
from requests.adapters import HTTPAdapter
from requests.packages.urllib3.util.retry import Retry

app = Flask(__name__)

WEATHER_API_URL = "https://api.example.com/weather"

def requests_retry_session(
    retries=3,
    backoff_factor=0.3,
    status_forcelist=(500, 502, 504),
    session=None,
):
    session = session or requests.Session()
    retry = Retry(
        total=retries,
        read=retries,
        connect=retries,
        backoff_factor=backoff_factor,
        status_forcelist=status_forcelist,
    )
    adapter = HTTPAdapter(max_retries=retry)
    session.mount("http://", adapter)
    session.mount("https://", adapter)
    return session

@app.route('/get_weather', methods=['GET'])
def get_weather():
    city = request.args.get('city')
    try:
        response = requests_retry_session().get(WEATHER_API_URL, params={"city": city})
        response.raise_for_status()
        weather_data = response.json()
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}, 500

    return weather_data
```

在此示例中， Copilot建议包括设置重试会话，以便在代码因特定状态代码（500、502、504）而失败时自动重试请求。
`backoff_factor` 会逐渐增加重试之间的延迟，有助于避免进一步超出 API 的速率限制。

## 延伸阅读

* [GitHub Copilot的提示工程](/zh/copilot/concepts/prompting-and-context/prompt-engineering)
* [使用 GitHub Copilot 的最佳做法](/zh/copilot/get-started/best-practices)