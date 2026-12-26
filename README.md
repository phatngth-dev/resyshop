# resyshop

ResyShop — a .NET solution.

[![.NET](https://img.shields.io/badge/.NET-11.0.101-512BD4?logo=dotnet)](https://dotnet.microsoft.com)
[![License: MITNC-1.1](https://img.shields.io/badge/license-MITNC--1.1-lightgrey)](LICENSE)

## Table of Contents

- [About](#about)
- [Getting Started](#getting-started)
- [Project Structure](#project-structure)
- [Git Conventions](#git-conventions)
  - [Commit Messages](#commit-messages)
  - [Branch Naming](#branch-naming)
- [Contributing](#contributing)
- [License](#license)

## About

ResyShop is a .NET application targeting the .NET SDK specified in `global.json`.

## Getting Started

### Prerequisites

- [.NET SDK](https://dotnet.microsoft.com/download) version 11.0.101 (see `global.json`)

### Build

```bash
dotnet build
```

### Run

```bash
dotnet run
```

### Test

```bash
dotnet test
```

## Project Structure

```text
resyshop/
├── .editorconfig      # Code style and formatting settings
├── .gitignore         # Git ignore rules (Visual Studio / .NET)
├── global.json        # .NET SDK version pinning
├── LICENSE            # MIT + No Capture License (MITNC-1.1)
└── README.md          # This file
```

## Git Conventions

This project follows standard Git conventions for commit messages and branch naming.

### Commit Messages

Commit messages follos the [Conventional Commits 1.0.0](https://www.conventionalcommits.org/) specification:

```
<type>[optional scope][!]: <description>

[optional body]

[optional footer(s)]
```

**Format:** `type(scope): description`

| Type | When to use |
|------|-------------|
| `feat` | A new feature (correlates with MINOR in SemVer) |
| `fix` | A bug fix (correlates with PATCH in SemVer) |
| `docs` | Documentation only changes |
| `style` | Changes that do not affect the meaning of the code (white-space, formatting, missing semi-colons, etc.) |
| `refactor` | A code change that neither fixes a bug nor adds a feature |
| `perf` | A code change that improves performance |
| `test` | Adding missing tests or correcting existing tests |
| `build` | Changes that affect the build system or external dependencies |
| `ci` | Changes to CI configuration files and scripts |
| `chore` | Other changes that don't modify src or test files |

**Breaking changes:** Indicate with `!` after the type/scope, e.g. `feat!: ...` or `feat(api)!: ...`, or with a `BREAKING CHANGE:` footer.

**Examples:**

```text
feat: add user authentication
fix(api): resolve null reference in order handler
docs: update installation instructions
chore: initialize repository with project structure
```

### Branch Naming

Branches use a type prefix followed by a short, descriptive slug:

```
<type>/<description>
```

| Prefix | Purpose |
|--------|---------|
| `feature/` | New feature development |
| `bugfix/` | Bug fixes |
| `hotfix/` | Urgent production fixes |
| `release/` | Release preparation |
| `chore/` | Maintenance and non-code changes |

**Examples:**

```text
feature/user-authentication
bugfix/fix-null-reference-order-handler
hotfix/security-patch-v1
release/v1.0.0
chore/update-dependencies
```

(�Default branch:** `main`

## Contributing

1. Fork the repository
2. Create a branch from `main` using the branch naming convention above
3. Make your changes
4. Commit using the Conventional Commits format above
5. Push to your fork and open a pull request

## License

This project is licensed under the **MIT + No Capture License (MITNC-1.1)** — see the [LICENSE](LICENSE) file for details.
