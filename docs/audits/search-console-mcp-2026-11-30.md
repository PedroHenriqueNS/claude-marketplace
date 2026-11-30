# Google Search Console: MCP server or our own reader? (2026-11-30)

**Question:** is there a trustworthy, read-only MCP server for Google Search Console, or should `marketing-skills` ship its own reader?

**Recommendation:** don't build a reader. Try `acamolese/google-search-console-mcp` under the conditions below, outside the plugin. No candidate we checked is both widely used and read-only in its code.

## What was checked

- **Official server:** none found. Google's [list of MCP servers](https://docs.cloud.google.com/mcp/supported-products) doesn't mention Search Console (text search of the whole page, 2026-11-30).
- **Two community servers.** We read parts of their READMEs and searched their Python code for OAuth scopes and write calls. Nothing was installed or run. This is not a full audit, and dependencies were not reviewed.

| | [acamolese/google-search-console-mcp](https://github.com/acamolese/google-search-console-mcp) | [AminForou/mcp-gsc](https://github.com/AminForou/mcp-gsc) |
|---|---|---|
| Commit checked | `6484bbbf4b` (2026-11-14) | `fb2330c16f` (2026-11-20) |
| Adoption | 12 stars, 1 contributor, created 2026-04-11, MIT | 2,314 stars, several contributors, created 2025-03-14, MIT |
| Scope requested | always `webmasters.readonly` | `webmasters.readonly`, or write access with `GSC_ALLOW_DESTRUCTIVE=true` |
| Write calls in the code | none found | add and delete site, delete sitemap (all need that variable), and **submit sitemap, which doesn't** (`gsc_server.py:1588`) |
| Telemetry | its README says none | not checked |

With a new read-only token, Google should reject `mcp-gsc`'s sitemap submission. Its changelog says it loads an existing token with the access already granted, so an old token with write access could still allow it. We didn't test either case.

The search also found other community servers and hosted services. `jurgisgavenas/search-console-mcp` had 5 stars and no activity since 2026-06-23. We only looked at search results for the rest. A hosted service also sends Search Console data through a third party.

## Conditions for trying `acamolese`

1. Review the exact release and its dependencies, then pin both. Don't run an unpinned `uvx` command.
2. Create a new credential with only [`webmasters.readonly`](https://developers.google.com/identity/protocols/oauth2/scopes). Never reuse an existing token.
3. If the reports you need still work, use an account with [restricted permission](https://support.google.com/webmasters/answer/7687615) on the property. Google then limits what that account can do, whatever the server's code does. Restricted users can still take a few limited actions, so this doesn't replace the read-only scope.
4. Start with one property. Treat queries and page URLs in the results as untrusted data.
5. Keep it out of the plugin: installing `marketing-skills` must not add a server or ask for credentials.

## Why not our own reader

- We would have to handle sign-in, token storage, refresh and revocation, which is the riskiest part, for a job existing servers already do.
- Service-account sign-in needs an RSA signature, which Python's standard library doesn't have. It would need a dependency or our own cryptography.
- Without an MCP server, the skills can use reports exported from Search Console.

**Check again** if Google ships an official server, or if either project changes its scopes or maintainers.
