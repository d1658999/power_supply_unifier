<!-- Sync Impact Report
Version change: 0.0.0 -> 1.0.0 (Initial ratification)
Modified principles: All (Initial definition)
Added sections: Core Principles, Governance
Removed sections: None
Templates requiring updates: None
-->
# power_supply_unifier Constitution

## Core Principles

### I. Pythonic & Readable
Code MUST adhere to Python best practices (PEP 8). Readability counts. Use idiomatic Python constructs over complex abstractions. Code should be self-documenting where possible, with comments explaining *why*, not *what*.

### II. MVP & Simplicity
Focus on the Minimum Viable Product. Do not overdesign. Follow YAGNI (You Aren't Gonna Need It). Solutions should be simple, solving the immediate problem without unnecessary layers or future-proofing for unproven requirements.

### III. High Quality & Testable
Quality is non-negotiable. All features MUST be testable. High test coverage is expected. TDD is preferred; at minimum, comprehensive tests MUST accompany all new features. "High quality" implies correctness, reliability, and maintainability.

### IV. Minimal Dependencies
Keep the dependency tree shallow. Use the standard library where feasible. External dependencies should be justified by significant value addition to avoid bloat and maintenance overhead.

## Governance

### Amendment Process
This constitution is the supreme source of truth for engineering practices. Amendments require a Pull Request with a "Constitution Check" impact analysis. Changes to principles trigger a MAJOR version bump if restrictive, or MINOR if additive.

### Compliance
All code reviews MUST verify compliance with these principles. Non-compliant code (e.g., overengineered solutions, untestable code, non-idiomatic Python) MUST be rejected.

**Version**: 1.0.0 | **Ratified**: 2025-12-03 | **Last Amended**: 2025-12-03