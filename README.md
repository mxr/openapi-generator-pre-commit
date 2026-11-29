# openapi-generator-pre-commit

Run openapi-generator-cli in pre-commit without a Java install.

For pre-commit: see https://github.com/pre-commit/pre-commit

For openapi-generator-cli: see https://github.com/OpenAPITools/openapi-generator-pip

### Background

This hook installs `openapi-generator-cli[jdk4py]`, which bundles a JDK, so `openapi-generator-cli` commands work out of
the box. A daily cron releases new versions in lockstep with `openapi-generator-cli` releases on PyPI.

### Using openapi-generator-cli with pre-commit

Add this to your `.pre-commit-config.yaml`:

```yaml
-   repo: https://github.com/mxr/openapi-generator-pre-commit
    rev: ''  # Use the sha / tag you want to point at
    hooks:
    -   id: openapi-generator
        # specify validate, generate, etc. each command requires another 'hooks' block
        args: [validate, -i, openapi.yaml]
        # default shown here; override based on your project setup
        files: '(^|/)(openapi|.*[.](json|ya?ml))$'
```
