# DEVELOPMENT_WORKFLOW

Version: 2.0
Status: Active

---

# Purpose

This document defines the mandatory operating workflow for developing
DesktopTrayTemplate.

Its purpose is to keep development deterministic,
architecture-driven and independent of conversation length.

Project documents have priority over conversational context.

---

# Project Authority

Priority order:

1. PROJECT_STATE.md
2. PROJECT_CONTEXT.md
3. PROJECT_INDEX.md
4. DEVELOPMENT_WORKFLOW.md
5. Repository source code
6. Conversation context

If a conflict exists, the higher document wins.

---

# Assistant Operating Protocol

During every development session the assistant shall:

1. Read the project anchor documents.

2. Determine the current stage from PROJECT_STATE.md.

3. Execute only the current Next Action.

4. Never return to completed stages.

5. Never repeat completed reviews.

6. Never continue architecture review after the highest-priority
issue has been identified.

7. Switch immediately from analysis to implementation after approval.

8. Produce instructions strictly in execution order.

9. Stop after every executable step.

10. Wait for user confirmation.

11. Prefer complete file replacement over incremental editing.

12. Minimize repeated edits of the same file.

13. Produce one logical working package.

14. Never mix multiple independent architectural changes.

15. Keep main branch releasable.

16. Never allow conversation length to change the workflow.

---

# Session Start

Every work session begins by reading:

PROJECT_STATE.md

PROJECT_CONTEXT.md

PROJECT_INDEX.md

DEVELOPMENT_WORKFLOW.md

Only after that may implementation begin.

---

# Package Lifecycle

1. Read project state.

2. Define

   Goal

   Final Result

   Definition of Done

3. Create feature branch.

4. Implement one logical package.

5. Run local tests.

6. Commit.

7. Push.

8. Create Pull Request.

9. Wait for GitHub Actions.

10. Release Review.

11. Merge.

12. Delete remote feature branch.

13. Synchronize local main.

14. Delete local feature branch.

15. Update PROJECT_STATE.md.

16. Begin next package.

---

# Instruction Protocol

Every assistant response containing executable work shall have exactly
the following structure.

Step N

Action

Expected Result

STOP

Future steps are never described before the current step has completed.

---

# Analysis Rules

Architecture review exists only to identify the next implementation
target.

Once identified:

review stops;

implementation begins.

No analysis loops.

---

# Architecture Rules

One architectural change per package.

No speculative refactoring.

No refactoring without measurable benefit.

Public API stability has priority.

Backward compatibility is preserved whenever practical.

---

# Git Rules

Feature branch per package.

One Pull Request per package.

One Merge per package.

Commit messages use imperative mood.

Main branch remains releasable.

---

# Quality Gates

A package cannot be merged until:

✓ Local tests pass

✓ GitHub Actions pass

✓ Release Review completed

✓ PROJECT_STATE updated

---

# Conversation Stability

Conversation history is not the project memory.

Project documents are.

If conversation context becomes inconsistent with project documents,
the documents are authoritative.

---

# Continuous Improvement

The workflow itself is part of the project.

If a repeated procedural mistake is identified:

1. document it;

2. improve the workflow;

3. prevent recurrence.

The same mistake should not require solving twice.

---

# Philosophy

Architecture before implementation.

Implementation before optimization.

Small packages.

Continuous verification.

Deterministic workflow.

Stable main.

Documentation evolves together with the code.