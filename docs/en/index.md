# fastapi-ratelimits

Control how often clients can call your FastAPI endpoints. Add rate limits as
FastAPI dependencies and store counters in memory or Redis using the asynchronous
strategies from [limits](https://limits.readthedocs.io/en/stable/async.html).
Requires Python 3.11 or newer.

[Set up your first limit](quickstart.md){ .md-button .md-button--primary }

- [FastAPI dependencies](dependencies.md) shows where to declare `Depends`
  for operations, routers, and the whole app.
- [Rules and identity](rules.md) explains quotas per route, shared quotas, and
  dynamic costs.
- [Storage and strategies](storage.md) covers Redis across workers and choosing
  a rate limit strategy.
- [Responses and headers](responses.md) shows how to handle `429` and `503`
  and expose quota information to clients.
- [API reference](reference.md) documents the public Python interface.

## Credits

`fastapi-ratelimits` was inspired by [SlowAPI](https://github.com/laurentS/slowapi), which itself originated as an adaptation of Flask-Limiter. While SlowAPI follows a Flask-inspired, decorator-based approach, this project was created to provide a more idiomatic FastAPI experience, embracing its native dependency injection system (`Depends`) as a core design principle. This approach makes rate limiting more composable and allows developers to seamlessly reuse existing application dependencies, such as authentication and dynamic quota rules. Like SlowAPI, this project is powered by the excellent [limits](https://github.com/alisaifee/limits) library, which handles the underlying rate limiting algorithms and storage backends.
