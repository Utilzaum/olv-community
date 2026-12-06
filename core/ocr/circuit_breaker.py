"""Transições de circuito persistidas pelo gerenciador de quota."""
from enum import Enum


class Circuito(str, Enum):
    __str__ = str.__str__

    CLOSED = 'CLOSED'
    OPEN = 'OPEN'
    HALF_OPEN = 'HALF_OPEN'


SUSPENDE = frozenset({'AUTENTICACAO', 'AUTORIZACAO', 'MODELO_INDISPONIVEL'})
FALHAS = frozenset({'COMUNICACAO', 'TIMEOUT', 'PROVEDOR_INDISPONIVEL'})


def estado_circuito(estado, agora):
    if estado['suspenso'] or estado['ate'] > agora:
        return Circuito.OPEN
    return Circuito.HALF_OPEN if estado['ate'] else Circuito.CLOSED


def registrar(db, estado, reserva, agora, codigo, retry_after, config):
    if codigo in SUSPENDE:
        db.execute('UPDATE estado SET suspenso=1, geracao_circuito=geracao_circuito+1')
        return
    if codigo == 'QUOTA':
        espera = config.cooldown_429_seconds if retry_after is None else retry_after
        db.execute('UPDATE estado SET ate=max(ate, ?), geracao_circuito=geracao_circuito+1',
                   (agora + max(1, espera),))
        return
    if estado['geracao_circuito'] != reserva['geracao_circuito']:
        return
    if codigo is None:
        db.execute('DELETE FROM falhas')
        db.execute('UPDATE estado SET ate=0')
    elif codigo in FALHAS or reserva['sonda']:
        db.execute('DELETE FROM falhas WHERE instante <= ?', (agora - config.failure_window_seconds,))
        db.execute('INSERT INTO falhas VALUES (?)', (agora,))
        total = db.execute('SELECT count(*) FROM falhas').fetchone()[0]
        if reserva['sonda'] or total >= config.failure_threshold:
            db.execute('UPDATE estado SET ate=?, geracao_circuito=geracao_circuito+1',
                       (agora + config.open_duration_seconds,))
            db.execute('DELETE FROM falhas')
    else:
        db.execute('DELETE FROM falhas')
