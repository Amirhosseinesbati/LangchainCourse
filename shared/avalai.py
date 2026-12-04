"""Shared, offline-by-default configuration for AvalAI course examples."""
from dataclasses import dataclass, field
import os
from typing import Mapping

BASE_URLS = frozenset({
    'https://api.avalai.ir/v1',
    'https://api.avalapis.ir/v1',
    'https://api.avalai.org/v1',
})


@dataclass(frozen=True)
class Settings:
    api_key: str = field(repr=False)
    base_url: str = 'https://api.avalai.ir/v1'
    model: str = 'gpt-4.1-mini'
    embedding_model: str = 'text-embedding-3-small'
    live: bool = False


def settings(env: Mapping[str, str] | None = None) -> Settings:
    env = os.environ if env is None else env
    live = env.get('AVALAI_LIVE', '0').strip()
    if live not in {'0', '1'}:
        raise ValueError('AVALAI_LIVE must be 0 or 1')
    base = env.get('AVALAI_BASE_URL', 'https://api.avalai.ir/v1').strip().rstrip('/')
    if base not in BASE_URLS:
        raise ValueError('AVALAI_BASE_URL must be an official AvalAI endpoint')
    key = env.get('AVALAI_API_KEY', '').strip()
    if live == '1' and not key:
        raise ValueError('Set AVALAI_API_KEY in your private environment')
    model = env.get('AVALAI_MODEL', 'gpt-4.1-mini').strip()
    embedding = env.get('AVALAI_EMBEDDING_MODEL', 'text-embedding-3-small').strip()
    if not model or not embedding:
        raise ValueError('Model identifiers must not be empty')
    return Settings(key, base, model, embedding, live == '1')


def client_kwargs(cfg: Settings) -> dict:
    if not cfg.live:
        raise RuntimeError('Course is offline; explicitly enable live mode first')
    if not cfg.api_key or cfg.base_url not in BASE_URLS:
        raise ValueError('Invalid AvalAI credentials or endpoint configuration')
    return {'api_key': cfg.api_key, 'base_url': cfg.base_url, 'timeout': 30.0, 'max_retries': 0}
