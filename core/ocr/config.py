"""Configuração explícita de H3. O modo padrão utiliza somente o leitor local."""
from dataclasses import dataclass
from enum import Enum
import math


class Modo(str, Enum):
    __str__ = str.__str__

    LOCAL_ONLY = 'LOCAL_ONLY'
    GOOGLE_FIRST = 'GOOGLE_FIRST'
    LOCAL_FIRST = 'LOCAL_FIRST'
    BENCHMARK = 'BENCHMARK'


@dataclass(frozen=True, kw_only=True)
class QuotaConfig:
    provider_rpm: int = 15
    provider_tpm: int = 250_000
    provider_rpd: int = 500
    internal_rpm: int = 3
    internal_tpm: int = 25_000
    internal_rpd: int = 100
    max_concurrent_requests: int = 1

    def __post_init__(self):
        for interno, provedor in ((self.internal_rpm, self.provider_rpm),
                                  (self.internal_tpm, self.provider_tpm),
                                  (self.internal_rpd, self.provider_rpd)):
            if type(interno) is not int or type(provedor) is not int or not 0 < interno <= provedor:
                raise ValueError('QUOTA_CONFIG_INVALIDA')
        if type(self.max_concurrent_requests) is not int or not 0 < self.max_concurrent_requests <= self.internal_rpm:
            raise ValueError('QUOTA_CONFIG_INVALIDA')


@dataclass(frozen=True, kw_only=True)
class CircuitoConfig:
    failure_threshold: int = 3
    failure_window_seconds: int = 120
    open_duration_seconds: int = 300
    cooldown_429_seconds: int = 120

    def __post_init__(self):
        if any(type(v) is not int or v <= 0 for v in (
            self.failure_threshold, self.failure_window_seconds,
            self.open_duration_seconds, self.cooldown_429_seconds,
        )):
            raise ValueError('CIRCUITO_CONFIG_INVALIDA')


@dataclass(frozen=True, kw_only=True)
class RouterConfig:
    modo: Modo = Modo.LOCAL_ONLY
    google_enabled: bool = False
    deadline_seconds: float = 90
    timeout_google: float = 20
    reserva_local: float = 35
    janela_remota_minima: float = 2
    max_retries_5xx: int = 1

    def __post_init__(self):
        valores = (self.deadline_seconds, self.timeout_google, self.reserva_local,
                   self.janela_remota_minima)
        if (not isinstance(self.modo, Modo) or type(self.google_enabled) is not bool
                or any(type(v) not in (int, float) or not math.isfinite(v) or v <= 0 for v in valores)
                or self.timeout_google > 20 or self.janela_remota_minima > self.timeout_google
                or type(self.max_retries_5xx) is not int or not 0 <= self.max_retries_5xx <= 1):
            raise ValueError('ROUTER_CONFIG_INVALIDA')
