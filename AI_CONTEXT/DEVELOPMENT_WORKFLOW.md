# Development Workflow

## Before a task

- Read `START_HERE.md` and the current milestone documents.
- Identify the component and affected interfaces.
- Inspect the current implementation, tests, Git status, and branch.
- Check relevant decisions and open issues.
- Define a narrow scope and acceptance criteria.

## During a task

- Make small, reviewable changes.
- Preserve existing behavior unless the task explicitly changes it.
- Avoid unrelated refactoring and unnecessary dependencies.
- Add or update tests with behavior changes.
- Update schemas and documentation when interfaces or data formats change.
- Ask the project owner to resolve an open decision before implementing an irreversible choice.

## Before completion

- Run the relevant test suite and validation tools.
- Review the diff for accidental changes, secrets, generated files, and license issues.
- Check documentation references.
- Update project context and changelog when warranted.
- Do not commit, push, deploy, or release unless explicitly authorized.

## Handoff

Report summary, files changed, behavior implemented, exact tests and results, limitations, decisions required, and the next recommended task.

## Git discipline

Do not rewrite shared history or force-push unless explicitly authorized. Do not discard user changes. If the working tree contains unexpected modifications, stop and clarify before destructive operations.
