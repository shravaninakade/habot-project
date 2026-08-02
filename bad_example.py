title = "HabotConnect Secret Detection Rules"

[[rules]]
  id = "generic-api-key"
  description = "Generic hardcoded API key or secret assignment"
  regex = '''(?i)(api[_-]?key|secret[_-]?key|access[_-]?token)\s*=\s*['"][A-Za-z0-9_\-]{16,}['"]'''
  tags = ["key", "API", "generic"]

[[rules]]
  id = "gcp-service-account-key"
  description = "Embedded GCP service account private key"
  regex = '''"type":\s*"service_account"'''
  tags = ["key", "GCP"]

[allowlist]
  description = "Ignore test fixtures explicitly marked as fake"
  paths = ['''.*_FAKE_FOR_DEMO\.py''']
