from dataclasses import dataclass

DEFAULT_LOG_FORMAT = "%(asctime)s - %(name)s - %(levelname)s - %(message)s"

@dataclass
class Config:
    success_on_attempt: int = 3

config: Config = Config(
    success_on_attempt=4,
)