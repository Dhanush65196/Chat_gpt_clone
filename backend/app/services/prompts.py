from app.config import settings


def load_system_prompt() -> str:
    prompt_file = settings.prompts_dir / "system.md"
    if prompt_file.exists():
        return prompt_file.read_text(encoding="utf-8").strip()
    return "You are a helpful assistant."
