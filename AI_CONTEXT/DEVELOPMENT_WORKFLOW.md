# Development Workflow

## 1. Before a task

- Read `START_HERE.md`.
- Identify the component and affected interfaces.
- Inspect the current implementation, tests, and Git status.
- Check relevant decisions and open issues.
- Define a narrow scope and acceptance criteria.

## 2. During a task

- Make small, reviewable changes.
- Preserve existing behavior unless the task explicitly changes it.
- Avoid unrelated refactoring.
- Add or update tests with behavior changes.
- Update schemas and documentation when interfaces or data formats change.
- Ask for project-owner approval when a change crosses an unresolved decision.

## 3. Before completion

- Run the relevant test suite and validation tools.
- Review the diff for accidental changes, secrets, generated files, and license issues.
- Check documentation references.
- Update the project context and changelog when warranted.
- Do not commit or push unless explicitly authorized by the repository owner or task.

## 4. Handoff format

Provide a concise report with:
- Summary
- Files changed
- Tests and validation (commands and results)
- Limitations or failures
- Decisions required
- Suggested next task

## 5. Git discipline

Do not rewrite shared history or force-push unless explicitly authorized. Do not discard user changes. If the working tree contains unexpected modifications, stop and clarify before destructive operations.
