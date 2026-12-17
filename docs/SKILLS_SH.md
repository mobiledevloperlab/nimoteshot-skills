# Skills.sh / open Agent Skills distribution

Official references:
- Agent Skills specification: <https://agentskills.io/specification>
- Skills CLI: <https://github.com/vercel-labs/skills>
- Registry: <https://skills.sh>

## Install with the skills CLI

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --skill nimoteshot -g \
  -a claude-code -a codex -a cursor --copy -y
```

Preview without installing:

```bash
npx skills add mobiledevloperlab/nimoteshot-skills --list
```

The repository follows the standard discovery layout `skills/nimoteshot/SKILL.md`; its frontmatter matches the spec (`name` lowercase/hyphenated, description ≤1024 characters, optional license/compatibility/metadata).

## Verify registry discovery

```bash
npx skills find nimoteshot
```

Check the public registry page: <https://skills.sh/mobiledevloperlab/nimoteshot-skills>.

## If the registry has not indexed the repository yet

1. Confirm the repository is public and `skills/nimoteshot/SKILL.md` is present on the default branch.
2. Open an issue or pull request in the skills ecosystem repository (<https://github.com/vercel-labs/skills>) with the repository URL and the `npx skills add --list` output.
3. Keep the `SKILL.md` name stable (`nimoteshot`); renaming breaks existing installs and lock files.
4. Re-run `npx skills find nimoteshot` and record the actual output. Do not claim registry ranking until it appears.
