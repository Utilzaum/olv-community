"""CLI do Assistente de Audiências."""
import argparse
import sys

from . import extractor, ics_builder, ocr, store, watcher


TEXTO_DEMO = """
Processo: 0000000-00.2099.0.00.0000
Evento: Conciliação
Data: 15/04/2099
Início: 14:30
Partes: PESSOA AUTORA FICTÍCIA x PESSOA RÉ FICTÍCIA
"""


def resumo(a):
    l = ["⚖️  " + (a.titulo or "(sem título)")]
    i = a.dt_inicio
    quando = i.strftime("%d/%m/%Y %H:%M") if i else ""
    if a.fim and a.dt_fim:
        quando += " → " + a.dt_fim.strftime("%H:%M")
    campos = [
        ("Processo", a.processo),
        ("Quando", quando),
        ("Modo", a.modalidade),
        ("Órgão", a.orgao),
        ("Sala", a.sala),
        ("Tipo", a.tipo),
        ("Link", a.link),
        ("ID/Senha", (a.meeting_id + " / " + a.senha) if a.meeting_id else ""),
        ("Situação", a.situacao),
    ]
    for nome, valor in campos:
        if valor:
            l.append("    " + nome.ljust(9) + ": " + valor)
    if a.observacoes:
        l.append("    " + a.observacoes)
    return "\n".join(l)


def processar_texto(texto, origem, *, gravar_rascunhos=False):
    auds = extractor.extrair_audiencias(texto, origem=origem)
    if not auds:
        print("⚠️ Nenhuma audiência identificada no texto/imagem.")
        return
    for a in auds:
        print(resumo(a), "\n")
    if gravar_rascunhos:
        for a in auds:
            a.status_revisao = "pendente"
        n_new, n_upd = store.upsert_many(auds)
        print("%d rascunho(s) novo(s), %d atualizado(s). Revise antes de exportar." % (n_new, n_upd))


def main():
    p = argparse.ArgumentParser(prog="audiencias")
    sub = p.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("img")
    s.add_argument("caminhos", nargs="+")
    s.add_argument("--gravar-rascunhos", action="store_true")
    s = sub.add_parser("txt")
    s.add_argument("--texto", default="")
    s.add_argument("--gravar-rascunhos", action="store_true")
    sub.add_parser("listar")
    s = sub.add_parser("ics")
    s.add_argument("--out", default="")
    sub.add_parser("watch")
    sub.add_parser("demo")
    args = p.parse_args()

    if args.cmd == "img":
        for c in args.caminhos:
            print("🔎 OCR de " + c + " ...")
            processar_texto(ocr.ocr_imagem(c), origem=c, gravar_rascunhos=args.gravar_rascunhos)
    elif args.cmd == "txt":
        texto = args.texto or sys.stdin.read()
        processar_texto(texto, origem="texto", gravar_rascunhos=args.gravar_rascunhos)
    elif args.cmd == "listar":
        for a in store.listar():
            print(resumo(a), "\n")
    elif args.cmd == "ics":
        confirmadas = [a for a in store.listar() if a.status_revisao == "confirmada"]
        out = ics_builder.salvar_agenda(confirmadas, args.out)
        print("📅 Gerado: " + str(out))
    elif args.cmd == "watch":
        watcher.loop()
    elif args.cmd == "demo":
        processar_texto(TEXTO_DEMO, origem="demo")
