---
type: concept
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]", "[[raw/tools/ai-engineer/2026-04-19-the-future-of-mcp-david-soria-parra-anthropic]]"]
related: ["[[2026-04-28 Cross-App Access for MCP]]", "[[2026-04-19 The Future of MCP]]", "[[Agent Identity]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[WorkOS]]", "[[Model Gateway]]", "[[Agent Security]]", "[[Enterprise AI Adoption]]", "[[Claude Code]]", "[[Cursor]]"]
supersedes: []
superseded_by: []
tags: [tools, security, mcp, identity, enterprise]
aliases: [XAA, ID-JAG, Identity Assertion JWT Authorization Grant, Identity Assertion Authorization Grant, Enterprise-Managed Authorization]
---

Cross-App Access (XAA) is an MCP authorization pattern in which the company identity provider brokers trust between an MCP client and an MCP server that both already use it for single sign-on. After one SSO login, the client obtains an ID-JAG (Identity Assertion JWT Authorization Grant) for each server from the IdP and exchanges it for an ordinary access token, so users see no per-server consent screens and IT controls which agents may reach which services ([[2026-04-28 Cross-App Access for MCP]]). It was on MCP's 2026 roadmap, built with identity providers such as Google and Okta ([[2026-04-19 The Future of MCP]]).

## Explanation

- Problem it answers (Garrett Galow, [[WorkOS]], April 2026): MCP uses plain OAuth, which assumes the two apps do not trust each other, so each server means a consent screen, IT cannot see or govern agent connections, and refresh tokens keep access alive for days to months after an SSO revocation ([[2026-04-28 Cross-App Access for MCP]]).
- The flow: (1) SSO to the IdP (ID token, refresh token); (2) the client requests an ID-JAG naming the server's audience, and the IdP checks that the user belongs to both apps and that policy lets this client request access to that server; (3) the server's authorization server verifies the ID-JAG with the IdP and issues an access token; (4) normal MCP calls with that token ([[2026-04-28 Cross-App Access for MCP]]).
- Revocation follows SSO: short access tokens (about 5 minutes) are re-minted through steps 2 and 3 only while the SSO session is live ([[2026-04-28 Cross-App Access for MCP]]).
- Admin side: an IdP policy per pair of apps (in Okta, a managed-connections portal: "Cursor can request access to Figma") ([[2026-04-28 Cross-App Access for MCP]]).
- Server side: support the JWT bearer grant type, accept and verify ID-JAGs from trusted IdPs, issue access tokens ([[2026-04-28 Cross-App Access for MCP]]).

![[raw/assets/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett/00-15-52.jpg]]

## Examples

- A beta XAA build of [[Claude Code]] logged in to Okta once and showed Figma's MCP server connected with no consent screen (demo, April 2026); WorkOS handles the client steps for Cursor and Anthropic ([[2026-04-28 Cross-App Access for MCP]]).

## Related Ideas

- [[Agent Identity]]: XAA authenticates the agent as the user, one answer to the separate-identity versus run-as-user question.
- [[Model Gateway]]: plugging the IdP in once at a gateway is the other route to the same goal.
- [[Model Context Protocol]], [[Agent Tool Protocols]] (hub).
- See also: [[Cursor]].

## Open Questions

- Authorization: XAA carries the user's own permissions; IdP-granted scoped access is discussed but not in the spec (April 2026) ([[2026-04-28 Cross-App Access for MCP]]).
- Support: in April 2026 only Okta (OIDC, with caveats) supported it, with SAML planned and Microsoft Entra absent; client behavior around the OAuth resource parameter differed across Claude Code, Codex and Claude Desktop ([[2026-04-28 Cross-App Access for MCP]]).
