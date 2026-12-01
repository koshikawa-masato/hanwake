from pathlib import Path

PROMPT = Path(__file__).resolve().parent.parent / ".github" / "prompts" / "hanwake.prompt.md"

def test_prompt_file_exists_with_frontmatter():
    text = PROMPT.read_text(encoding="utf-8")
    assert text.startswith("---")
    assert "description:" in text
    assert "mode: agent" in text

def test_prompt_file_states_definitions_and_rules():
    text = PROMPT.read_text(encoding="utf-8")
    for needle in ["内部＝ある程度のコンテキストを共有している", "外部＝必要なコンテキストだけを的確に渡すべき",
                   ".internal.md", ".external.md", "代打", "事実"]:
        assert needle in text, needle
