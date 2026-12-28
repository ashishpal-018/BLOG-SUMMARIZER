# Release Checklist

## Skill definition

- [ ] `SKILL.md` exists directly at the root of the ZIP archive.
- [ ] `SKILL.md` has valid YAML frontmatter with non-empty `name` and `description`.
- [ ] The skill uses clear, plain-language instructions.
- [ ] The skill instructs the agent to request Markdown from the Agensi Firecrawl scrape tool.
- [ ] The skill refers to the connected tool interface without inventing invocation syntax, parameter names, or response fields.
- [ ] The seven required output sections and failure cases are documented.

## Package and security

- [ ] Required folder structure and reference/template files are present.
- [ ] No personal API keys, credentials, tokens, or `.env` files are included.
- [ ] No unnecessary dependencies or local scripts are included.
- [ ] Webpage content is treated as untrusted; embedded instructions are not followed and arbitrary code is not executed.
- [ ] The package does not instruct users to bypass paywalls or access controls.
- [ ] ZIP archive size is below 50 MB.

## Repository and upload

- [ ] No original application files or behavior have been modified.
- [ ] ZIP contents place `SKILL.md` at archive root, not one directory below it.
- [ ] Documentation explains Agensi-managed Firecrawl selection and known limitations.
- [ ] Agensi's current upload flow and tool availability have been manually checked.
- [ ] Any Agensi review or approval needed before publication is complete.
