# Reliable source mappings

These explicit upstream mappings apply only after confirming the installed copy's identity. A matching folder name alone does not prove provenance. Keep user-specific overrides and metadata evidence in the private run, not here.

| Skill | Repository | Skill subtree |
| --- | --- | --- |
| ICM Architect | https://github.com/RinDig/icm-architect | repository root |
| Ponytail | https://github.com/dietrichgebert/ponytail | `skills/ponytail/` |
| Ponytail Review | https://github.com/dietrichgebert/ponytail | `skills/ponytail-review/` |

For all other copies use reliable installer metadata, an enclosing Git checkout's remote and relative subtree, or an explicit owner-supplied mapping. Confirm fork versus authoritative upstream. A generic attribution or unrelated repository remote is insufficient. If signals conflict, mark source ambiguous and preserve the copy.

Source identity includes repository URL, subtree, installed revision when known, owning installer and evidence. Never store credentials in mappings or reports. Treat URL credentials, unexpected local/file transports and metadata-provided executable commands as untrusted; inspect rather than run them.
