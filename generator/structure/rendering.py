"""Template loading and rendering.

Templates ship inside the package (generator/templates) and are located with
importlib.resources, so an installed wheel works from any working directory.
"""
from __future__ import annotations

import re
from importlib.resources import files
from string import Template
from typing import Any, Dict, Set

_PLACEHOLDER_PATTERN = re.compile(Template.pattern)


def default_templates_dir():
    """Return the packaged templates directory (generator/templates)."""
    return files("generator").joinpath("templates")


def load_template(templates_dir, template_path: str) -> str:
    """Load a template from a Path (user override) or Traversable (packaged)."""
    resource = templates_dir
    for part in template_path.split("/"):
        resource = resource.joinpath(part)

    if not resource.is_file():
        raise FileNotFoundError(f"Template not found: {template_path}")

    return resource.read_text(encoding="utf-8")


def find_placeholders(template_content: str) -> Set[str]:
    """All $name / ${name} placeholders, ignoring $$ escapes."""
    names: Set[str] = set()
    for match in _PLACEHOLDER_PATTERN.finditer(template_content):
        name = match.group("named") or match.group("braced")
        if name:
            names.add(name)
    return names


def render_template(
    template_content: str,
    context: Dict[str, Any],
    *,
    strict: bool = True,
) -> str:
    if strict:
        missing = sorted(find_placeholders(template_content) - set(context))
        if missing:
            raise ValueError(
                "Unknown template placeholder(s): " + ", ".join(missing)
            )

    return Template(template_content).safe_substitute(context)