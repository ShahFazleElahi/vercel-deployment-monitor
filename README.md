# Vercel Deployment Monitor

HTTP health and latency checker for explicitly configured Vercel deployment endpoints, with JSON output and CI exit codes.

![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white) ![License MIT](https://img.shields.io/badge/License-MIT-green)

## Quick start

Python 3.10+; standard library only. Clone or extract the repository, then run from its root.

```bash
python3 monitor.py https://your-project.vercel.app/api/health
python3 monitor.py https://your-project.vercel.app/api/health --timeout 10
```

## Scope and limitations

One-shot HTTP status probe; does not use Vercel account API, fetch deployment build states, measure uptime history or prove database health. 401/403 is marked protected, not necessarily down. Redirects are not followed. Only use URLs you trust and are authorized to monitor. Do not expose this CLI as a public URL-fetching service; it permits local addresses for development. No authentication bypass. Exit 1 if any endpoint is not healthy.



## Development

```bash
python3 -m unittest discover -s tests -v
```

Reference: [Vercel Deployment Protection](https://vercel.com/docs/deployment-protection).

## Contributing and security

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). Please do not publish real credentials, customer data or sensitive reports in issues.

## License

MIT — see [LICENSE](LICENSE).
