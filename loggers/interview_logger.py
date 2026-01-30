import json
from datetime import datetime
from pathlib import Path


class InterviewLogger:
    def __init__(self, participant_name: str):
        self.log = {
            "participant_name": participant_name,
            "turns": [],
            "final_feedback": None,
            "session_meta": {
                "participant_name_full": "Gerasimov Nikolay Evgenievich",
                "started_at": datetime.utcnow().isoformat()
            }
        }

    def log_turn(
        self,
        turn_id: int,
        user_message: str,
        internal_thoughts: str,
        agent_message: str
    ):
        self.log["turns"].append({
            "turn_id": turn_id,
            "user_message": user_message,
            "internal_thoughts": internal_thoughts,
            "agent_visible_message": agent_message
        })

    def save(self, path: str = "data/interview_log.json"):
        Path(path).parent.mkdir(parents=True, exist_ok=True)

        # фиксируем время окончания интервью
        self.log["session_meta"]["finished_at"] = datetime.utcnow().isoformat()

        with open(path, "w", encoding="utf-8") as f:
            json.dump(
                self.log,
                f,
                ensure_ascii=False,
                indent=2
            )
