# OWASP Web Security Testing Guide (WSTG) — Claude Skill

The **OWASP Web Security Testing Guide (WSTG)** packaged as a [Claude Agent Skill](https://docs.claude.com/en/docs/agents-and-tools/agent-skills/overview) and Claude Code plugin.

It gives Claude the complete OWASP methodology for web application and API penetration testing: all 136 WSTG test cases (WSTG-INFO, CONF, IDNT, ATHN, ATHZ, SESS, INJT, ERRH, CRYP, BUSL, CLNT, APIT, WASM), the testing checklist, tool and fuzzing appendices, and the reporting format. Claude loads only the test files a task needs, so the full guide doesn't fill the context window.

> Community packaging, not an official OWASP project. The guide's content belongs to the OWASP Foundation and WSTG contributors.

## What you can ask

- "Make a WSTG test plan for our Next.js app with a GraphQL API."
- "How do I test WSTG-ATHN-03 against this login flow?"
- "Review this Express route for the issues in the WSTG injection chapter."
- "Test my local app at http://localhost:3000 for IDOR / BOLA."
- "Write up this finding in WSTG report format."
- "Give me the WSTG checklist as a tracking sheet."

## Install

### Claude Code (plugin)

Type these in the Claude Code message box (they are slash commands, not shell commands):

```text
/plugin marketplace add selimozbas/owasp-web-security-testing-guide-skill
/plugin install owasp-web-security-testing-guide@owasp-web-security-testing-guide
```

Or run the equivalent CLI commands in a terminal:

```bash
claude plugin marketplace add selimozbas/owasp-web-security-testing-guide-skill
claude plugin install owasp-web-security-testing-guide@owasp-web-security-testing-guide
```

### Claude Code (manual)

```bash
git clone https://github.com/selimozbas/owasp-web-security-testing-guide-skill.git
cp -r owasp-web-security-testing-guide-skill/skills/owasp-web-security-testing-guide ~/.claude/skills/
```

### Claude.ai / Claude Desktop

Download the repository as a ZIP, zip the `skills/owasp-web-security-testing-guide` folder on its own, and upload it under **Settings → Capabilities → Skills**.

## Layout

```
skills/owasp-web-security-testing-guide/
├── SKILL.md            # workflow, reporting format, index of every WSTG test ID
└── references/
    ├── checklist.md    # all tests with objectives and a status column
    ├── 03-The_OWASP_Testing_Framework/ … 19-Appendix/   # the guide's chapters
scripts/build.py        # regenerates references/ and the index from upstream
UPSTREAM_VERSION        # the OWASP/wstg commit this build comes from
```

## Updating from upstream

```bash
git clone --depth 1 https://github.com/OWASP/wstg.git /tmp/wstg
python3 scripts/build.py /tmp/wstg
```

The current build tracks the WSTG **v5.0 development** branch (see `UPSTREAM_VERSION`). Images from the guide are not bundled; their captions are kept.

## Responsible use

The skill tells Claude to confirm authorization and scope before testing a live system. Only test systems you own or are explicitly permitted to test.

## License

Guide content: © OWASP Foundation and WSTG contributors, [CC BY-SA 4.0](LICENSE), from [OWASP/wstg](https://github.com/OWASP/wstg). Changes: chapters reorganized into skill reference files, images replaced by their captions, checklist converted to Markdown. This repository is distributed under the same license.
