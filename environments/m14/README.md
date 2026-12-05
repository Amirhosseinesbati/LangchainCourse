# محیط پروتکل‌ها | M14

این محیط را جدا از foundation و M13 بساز. قفل برای Python 3.12 تولید شده و نصب روی Linux/CPython 3.12 آزموده شده است.

```bash
python -m pip install --require-hashes -r environments/m14/protocols.lock.txt
python -m pip check
python -I projects/knowledge_mcp/smoke.py
```

این نسخه MCP 2.3.0، A2A SDK 1.4.0 و AG-UI Protocol 1.0.0 را قفل می‌کند. در SDK جدید Python، کلاس رسمی `MCPServer` است؛ مثال‌های قدیمی `mcp.server.fastmcp` و ویژگی‌های camelCase با این نسخه یکسان نیستند. [مهاجرت رسمی SDK](https://py.sdk.modelcontextprotocol.io/v2/migration/).

نتیجهٔ محلی stdio، کشف ابزار و منبع و پرامپت و رد موضوع نامعتبر را بررسی می‌کند. تفاوت نسخهٔ SDK و پروتکل مذاکره‌شده را در خروجی ببین. پوشش A2A، AG-UI، HTTP و احراز هویت باید در درس‌ها جداگانه اضافه و آزموده شود.
