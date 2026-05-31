# req2gherkin

A small CLI I use when helping client teams adopt more testable requirements. It calls Claude to extract Given/When/Then scenarios from requirement prose, then hands them back to the team to refine.

The point is not to automate testing away. The point is to give engineers a scaffold they can react to — *"what's missing, what's wrong, what would you write differently?"* Most teams find it easier to edit than to write from scratch.

## Install

```bash
pip install -e .
export ANTHROPIC_API_KEY=sk-...
```

## Use

```bash
req2gherkin examples/login.md > login.feature
```

Or via stdin:

```bash
cat requirement.md | req2gherkin -
```

## Example

Input: prose describing a user login requirement → [`examples/login.md`](examples/login.md)

Output: structured `.feature` file with scenarios → [`examples/login.feature`](examples/login.feature)

## How it works

One file, one prompt, no abstractions. The prompt lives in [`prompts/gherkin.md`](prompts/gherkin.md) so teams can adapt it to their domain — every regulated context has its own conventions about how scenarios are written.

The model defaults to `claude-sonnet-4-5`. Adjust via `--model`.

## Why I built it

Two patterns I see when coaching engineering teams:

1. Requirements come in as prose. Engineers turn them into tests. The translation step is where ambiguity either dies or gets baked in.
2. AI-assisted tooling that tries to do the *whole* job — generate tests, run them, fix them — removes the engineer from a conversation they need to be in.

This tool sits in the middle: it surfaces the scaffold, then steps back.

## Author

Blerta Toska — utvecklingsledare och linjechef, Malmö.
[LinkedIn](https://www.linkedin.com/in/blerta-toska)

## License

MIT.
