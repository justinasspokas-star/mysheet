# MySheetBloom 6.0 — local prototype

Open `index.html` in a browser to use all local generators, including the sample worksheet generator. Extract the entire ZIP first, preserving folders. Printing uses the browser's Print / Save PDF dialog.

## Optional AI connection (local testing only)

Requires Node.js 22+ and an OpenAI API account with billing enabled. No npm dependencies. Set environment variables in the terminal (never put API keys in HTML, JavaScript delivered to browsers, or Git):

```bash
export OPENAI_API_KEY='your-private-key'
export ENABLE_AI=1
node server.mjs
```

On Windows PowerShell use `$env:OPENAI_API_KEY='your-private-key'` and `$env:ENABLE_AI='1'`. Visit http://127.0.0.1:3000/ai-worksheet-generator/. `OPENAI_MODEL` is configurable (default `gpt-5.4-mini`); `PORT` defaults to 3000. Without the key and explicit enable switch, sample mode remains functional. `AI_SESSION_LIMIT` defaults to 20 provider calls per server process, with one concurrent call. This is not a permanent quota or billing cap. API calls incur provider charges. Live generation requires testing with real credentials; none are included.

The local server deliberately binds only to localhost and serves an allowlist of public files. Do not expose it directly on the internet. Before publishing AI features, implement authentication or robust abuse controls, durable per-user and global usage quotas, budget monitoring, moderation and appropriate privacy notices. Review educational answers before use. Do not enter student personal information. Sample language/science questions are fixed, not grade-adaptive. No real AI call was used to generate the sample worksheets.
