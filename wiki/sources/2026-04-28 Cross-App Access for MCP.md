---
type: source
created: 2027-01-01
updated: 2027-01-01
confidence: medium
status: current
sources: ["[[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]"]
related: ["[[Cross-App Access]]", "[[Agent Identity]]", "[[Model Context Protocol]]", "[[Agent Tool Protocols]]", "[[WorkOS]]", "[[Claude Code]]", "[[Cursor]]", "[[Agent Security]]", "[[2026-04-19 The Future of MCP]]"]
supersedes: []
superseded_by: []
tags: [tools, security, mcp, identity, enterprise]
aliases: [One Login to Rule Them All, Garrett Galow Talk, XAA Talk]
---

A 23-minute AI Engineer Europe talk (recorded April 2026, posted 28 April) by Garrett Galow, head of product at [[WorkOS]], on [[Cross-App Access]] (XAA) for MCP. MCP's OAuth assumes the client and server do not trust each other, so every server needs its own consent screen, tokens outlive an SSO revocation, and IT cannot see or govern which agents reach which services. XAA lets the company identity provider (Okta in the demo) broker trust: after one SSO login, the client exchanges the IdP's tokens for an ID-JAG (Identity Assertion JWT Authorization Grant) per server, and each server's authorization server swaps it for an ordinary short-lived access token. Demo: a beta XAA build of [[Claude Code]] connects to Figma's MCP server with no consent screen ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).

Video: https://www.youtube.com/watch?v=EmhRyw6xeT0

WorkOS sells authentication to Anthropic, Cursor and OpenAI and implements the client side of this flow for them; the talk is partly a product presentation.

## Key Points

### Death by consent screen

- In Cursor each MCP server needs its own connect click, a consent screen "you're not going to read", and a redirect, sometimes repeated for no clear reason; across a team with a half dozen to a dozen servers each, that is dozens of people clicking consent screens (01:18–02:32) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Why: MCP uses OAuth, built for two systems that do not trust each other ("yes, Cursor can have access to my Figma account"). Companies already run single sign-on through Okta or Microsoft Entra; MCP breaks that model because no app knows the user is the same person (02:32–03:38) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).

![[raw/assets/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett/00-02-20.jpg]]

### MCP is not enterprise ready

- Slide: IT lacks visibility into which MCP servers are in use; no central policy governs which AI agents can access which services (any client, including ones IT does not want, reaches Figma or Notion data); revocation of access does not invalidate OAuth credentials; new employees must connect every tool by hand (03:38–06:30) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Incident: his laptop was hit by the compromised npm Axios package about a week before. IT detected it, cut network access and invalidated his Okta sessions everywhere, but MCP connections and API keys not driven by the IdP had to be hunted down by hand. Refresh tokens give standing access for "days or weeks or even months" after SSO revocation, and many companies do not use SCIM to revoke fully (04:32–06:01) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]). See [[Agent Security]].

![[raw/assets/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett/00-05-36.jpg]]

### How XAA works

- The IdP stands in as trust provider: Cursor (client) and Figma (server) already trust Okta for login, so XAA bridges them and credentials are issued "without manual or human intervention" (06:35–07:36) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Demo: stock Claude Code shows Figma needing authentication; an XAA-enabled beta build runs `claude mcp xaa login` once (Okta login), and Figma then shows connected with no click (07:46–09:28) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Four systems: client, IdP, the resource authorization server and the resource server (the MCP server). Steps: (1) SSO to the IdP returns an ID token and refresh token; (2) the client asks the IdP for an ID-JAG for Figma, and the IdP checks the user belongs to both apps and that the client may request access to that server; (3) the client presents the ID-JAG to Figma's authorization server, which validates it against Okta and issues an access token; (4) the normal MCP OAuth call with a regular access token, "not a new type of credential" (09:28–11:54) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Steps 2 and 3 are invisible; login happens as often as company policy says (daily, weekly). Access tokens can be short-lived (about 5 minutes is common) and re-minted through the ID-JAG exchange while the SSO session lasts, so once the session is locked, access ends when the token expires: "a better security posture" (11:54–13:06) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).

### What each party implements

- IT: in Okta's managed-connections portal, allow one app to request access to another (Cursor may request Figma); users must still belong to both apps (13:06–14:14) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- MCP client (slide "Four Steps for MCP Clients"): configure SSO and XAA; request an ID-JAG from the IdP; exchange it for access tokens at each MCP server; call MCP servers. WorkOS supports steps 1 to 3, which is how Cursor and Anthropic do it (14:16–15:28) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- MCP server (slide): enable the JWT bearer grant type on the token endpoint; accept ID-JAG tokens signed by trusted enterprise IdPs; verify the ID-JAG with the IdP; issue access tokens. "WorkOS will soon support this flow" (15:29–16:22) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).

![[raw/assets/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett/00-14-58.jpg]]

### Q&A: limits and ecosystem gaps

- Authentication, not authorization: the user gets their own Figma permissions; IdP-granted scoped access is being discussed but is not in the spec (16:58–18:01) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Which app: the client names the audience (e.g. `mcp.figma.com`), which Okta maps to the Figma app; he does not think audience can be abused to widen scopes (18:01–19:19) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- Support in April 2026: Okta only, for OIDC connections, with caveats; SAML coming; Microsoft Entra not yet (19:19–20:08) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).
- An attendee reported fragmentation with Entra: Claude Code, Codex and Claude Desktop send the OAuth resource parameter differently, and Entra rejects mismatched resource and scope and lacks dynamic client registration (DCR), forcing a header-rewriting proxy. Galow: most clients and servers support DCR now; CIMD (Client ID Metadata Documents), which supersedes it, is about three months old and less supported (20:08–22:58) ([[raw/tools/ai-engineer/2026-04-28-one-login-to-rule-them-all-cross-app-access-for-mcp-garrett]]).

## Entities

- [[WorkOS]] (speaker's company), [[Claude Code]] (demo client), [[Cursor]]. Okta, Microsoft Entra, Figma, Notion (plain mentions). No Garrett Galow page (one talk).

## Concepts

- [[Cross-App Access]], [[Agent Identity]], [[Model Context Protocol]], [[Agent Tool Protocols]], [[Agent Security]] (revocation after compromise).

## Notable Quotes

- "MCP means death by consent screen" (slide, 01:18)
- "It's using a regular OAuth access token. It's not a new type of credential." (11:29)

## Transcript Corrections

- 00:14 "Garrett Gallo" → "Garrett Galow" (title)
- 00:50 "power off" → "power auth" (context)
- 09:53 "Octa" → "Okta" (slides, frame)
- 10:23 "ID Jag", "identity JWT authorization grant" → "ID-JAG", "Identity Assertion JWT Authorization Grant" (slides; description names the Identity Assertion Authorization Grant)
- 14:30 "XA support" → "XAA support" (context)
- 19:23 "Intra" → "Entra" (context; Microsoft Entra)
- 20:08 "Cloud Code", "Cloud Desktop" → "Claude Code", "Claude Desktop" (VOCABULARY.md)
- 21:00 "RFC 9728" kept as heard (OAuth Protected Resource Metadata; inference)
- 22:31 "CIMD ... I actually forgot what the CI stands for" → Client ID Metadata Documents (wiki page [[Model Context Protocol]]: spec 2025-11-25)

## Open Questions

- Scoped, IdP-granted permissions are not in the XAA spec yet; until then XAA only removes consent screens and ties token lifetime to the SSO session.
- The compromised-package incident ("NPM Axios package") is the speaker's account; the wiki has no other source on it.
