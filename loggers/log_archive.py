import json
from pathlib import Path
from datetime import datetime


def save_full_log_txt(
    log_data: dict,
    participant_name: str,
    base_dir: str = "data/log_history"
):

    Path(base_dir).mkdir(parents=True, exist_ok=True)

    timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    safe_name = participant_name.replace(" ", "_")

    filename = f"{timestamp}_{safe_name}.txt"
    file_path = Path(base_dir) / filename

    # сериализуем JSON красиво, но сохраняем как текст
    json_text = json.dumps(
        log_data,
        ensure_ascii=False,
        indent=2
    )

    with open(file_path, "w", encoding="utf-8") as f:
        f.write(json_text)

    return str(file_path)
