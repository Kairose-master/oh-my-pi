"""Load agent compaction prompts for benchmarks that supply no custom focus."""

import re
from pathlib import Path


def _find_agent_prompts() -> Path:
    for parent in Path(__file__).resolve().parents:
        for candidate in (
            parent / "packages" / "agent" / "src" / "compaction" / "prompts",
            parent / "agent" / "src" / "compaction" / "prompts",
        ):
            if candidate.exists():
                return candidate
    raise FileNotFoundError("Could not find agent compaction prompts")


_AGENT_PROMPTS = _find_agent_prompts()
_FOCUS_BLOCK = re.compile(
    r"\{%-?\s*if\s+additionalFocus\s*-?%\}.*?\{%-?\s*endif\s*-?%\}\n?",
    re.DOTALL,
)


def agent_prompt(name: str) -> str:
    """Load the benchmark prompt with the optional handoff focus block omitted."""
    return _FOCUS_BLOCK.sub("", (_AGENT_PROMPTS / name).read_text(encoding="utf-8"))
