"""
req2gherkin — turn prose requirements into Gherkin scenarios.

Usage:
    req2gherkin path/to/requirement.md > scenarios.feature
    cat requirement.md | req2gherkin -

A small CLI I use when helping client teams write more testable requirements.
The tool calls Claude to extract Given/When/Then scenarios from prose, then
hands them back to the team to refine.

The point is not to automate testing away — it's to give engineers a scaffold
they can react to. Most teams find it easier to edit than to write from scratch.
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

import anthropic
import click

PROMPT_PATH = Path(__file__).parent / "prompts" / "gherkin.md"


def load_prompt() -> str:
    return PROMPT_PATH.read_text(encoding="utf-8")


def generate_scenarios(requirement_text: str, *, model: str = "claude-sonnet-4-5") -> str:
    """Call Claude to turn requirement prose into Gherkin scenarios."""
    client = anthropic.Anthropic()
    response = client.messages.create(
        model=model,
        max_tokens=2000,
        system=load_prompt(),
        messages=[{"role": "user", "content": requirement_text}],
    )
    return response.content[0].text


@click.command()
@click.argument("input_file", type=click.File("r"), default="-")
@click.option("--model", default="claude-sonnet-4-5", help="Claude model to use")
def main(input_file, model: str) -> None:
    """Generate Gherkin scenarios from a requirement document."""
    if not os.environ.get("ANTHROPIC_API_KEY"):
        click.echo("ERROR: set ANTHROPIC_API_KEY in your environment", err=True)
        sys.exit(1)

    requirement_text = input_file.read().strip()
    if not requirement_text:
        click.echo("ERROR: input is empty", err=True)
        sys.exit(1)

    click.echo(generate_scenarios(requirement_text, model=model))


if __name__ == "__main__":
    main()
