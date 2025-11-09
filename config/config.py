from environs import Env
from dataclasses import dataclass
from aiogram.client.session.aiohttp import AiohttpSession

@dataclass
class TgBot:
    token: str

@dataclass
class LogSettings:
    level: str
    format: str

@dataclass
class Config:
    log: LogSettings
    bot:TgBot

def load_config(path: str | None = None) -> Config:
    env = Env()
    env.read_env(path, override=True)
    return Config(
        bot=TgBot(token=env('BOT_TOKEN')),
        log=LogSettings(level=env('LOG_LEVEL'), format=env('LOG_FORMAT'))
    )