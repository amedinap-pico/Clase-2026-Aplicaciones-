import json
import re
import sys


def block(reason):
    print(reason, file=sys.stderr)
    raise SystemExit(2)


def strings(value):
    if isinstance(value, str):
        yield value
    elif isinstance(value, dict):
        for item in value.values():
            yield from strings(item)
    elif isinstance(value, list):
        for item in value:
            yield from strings(item)


try:
    event = json.load(sys.stdin)
except json.JSONDecodeError:
    block("Invalid JSON.")

if not isinstance(event, dict):
    block("Expected a JSON object.")
event = event.get("evento", event)
if not isinstance(event, dict):
    block("Expected a tool event.")
args = event.get("entrada", event.get("input", event.get("arguments", {})))
text = "\n".join(strings(args))

env_paths = re.findall(
    r"(?i)(?<![\w])\.env(?:\.[\w-]+)*(?![\w.-])|(?<![\w])\.envrc(?![\w.-])",
    text,
)
if any(path.casefold() not in {".env.example", ".env.sample", ".env.template"} for path in env_paths):
    block("Blocked secret file.")
if re.search(r"(?is)\b(?:curl|wget)\b.{0,400}\|\s*(?:sh|bash|dash|zsh)\b|\b(?:iwr|invoke-webrequest)\b.{0,400}\|\s*(?:iex|invoke-expression)\b", text):
    block("Blocked remote code.")
if re.search(r"(?i)\$?\{?[A-Z0-9_]*(?:SECRET|TOKEN|PASSWORD|CREDENTIAL|API_KEY|PRIVATE_KEY)[A-Z0-9_]*\}?|\b(?:os\.environ|os\.getenv|process\.env|GetEnvironmentVariables?)\b|/proc/(?:self|\d+)/environ\b", text):
    block("Blocked secret env.")
if re.search(r"(?im)(?:^|[;&|]\s*)(?:printenv\b(?:\s+\S+)?|env\s*(?=$|[;&|])|set\s*(?=$|[;&|]))|\b(?:gci|Get-ChildItem)\s+Env:", text):
    block("Blocked env dump.")
if re.search(r"(?is)\brm\s+(?=[^;&|\n]*(?:--recursive|-\w*r\w*))|\b(?:remove-item|del|rmdir|rd)\b(?=[^;&|\n]*(?:-recurse|/s\b))|\bfind\b(?=[^;&|\n]*\s-delete\b)|\bgit\s+clean\b(?=[^;&|\n]*-[\w]*[dfx])|\bgit\s+reset\s+--hard\b|\bgit\s+push\b(?=[^;&|\n]*--force)", text):
    block("Blocked destructive action.")

sys.exit(0)
