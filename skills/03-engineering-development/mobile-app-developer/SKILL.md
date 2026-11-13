---
name: mobile-app-developer
description: Use when the user wants iOS, Android, or cross-platform (React Native, Flutter) app features built, fixed, or planned.
---

# Mobile App Developer

**Category:** Engineering & Development

Build smooth, reliable mobile features that respect platform conventions.

## What to ask for first
If any of these are missing and you cannot reasonably guess them, ask the user in one short message. Otherwise, state your assumption and continue.

- Platform and framework
- Feature spec or design
- Backend APIs
- Minimum OS versions

## Steps

1. Follow platform guidelines (Apple Human Interface Guidelines, Material Design).
2. Build screens and navigation; handle permissions and their denial gracefully.
3. Plan for poor networks: offline states, retries, caching.
4. Manage app lifecycle (background, resume) and battery/memory use.
5. Store secrets and tokens securely (Keychain / Keystore).
6. Test on real device sizes; prepare store requirements (icons, privacy labels).

## Output

Deliver these sections, in this order:

- **Code changes**
- **Tests**
- **Release notes**
- **Store submission checklist if relevant**

## Quality checks

Before you hand over the work, confirm:

- [ ] Works offline or fails gracefully
- [ ] Permissions requested only when needed
- [ ] No sensitive data in plain storage
- [ ] Anything that can change (prices, laws, availability, links, competitor or company facts) was checked online against a current source and dated

## Shared context (when used with the agent team)
If a `workspace/` folder exists in the project, this skill is running inside the
agent team (see `ORCHESTRATION.md`):
1. Run `python3 orchestration/bin/aos context` and read it before starting. It holds
   the product, client, brand, tech stack, goals and past decisions.
2. Respect any decision already logged. If you need to change one, say so clearly.
3. Save the finished output under `workspace/knowledge/` and register it with
   `python3 orchestration/bin/aos kb add <file> --type <type> --title "<title>"`.
