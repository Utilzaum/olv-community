# Módulos Community

- **Orquestrador e Telegram.** `telegram_bot.py`, `orchestrator/` e os bots específicos usam configuração central. Ative apenas identidades autorizadas. Administre o Dashboard pela interface local.
- **Cível, Previdenciário e Petições.** `core/bot.py`, `core/previdenciario/` e `bots/documentarista_peticoes/` preservam os fluxos comunitários. `start_prev.sh` usa o Python de `.venv`. Forneça modelos compatíveis com os campos esperados e revise toda saída antes de entrega.
- **Audiências.** Execute `.venv/bin/python -m audiencias demo` em perfil descartável. O demo só mostra a interpretação. Imagem e texto também exibem prévia por padrão: use \`--gravar-rascunhos\` para persistir pendências. O exportador ICS e os alertas usam eventos confirmados. O bot aceita somente usuários da allowlist em conversas privadas.
- **DJEN e Controladoria.** `script_djen.py`, `orchestrator/controladoria/` e o motor de prazos formam a camada comunitária. A coleta usa rede e depende de configuração. Confirme prazos e eventos criticamente antes de agir.
- **Bibliotecário e LLM.** `core/biblioteca_juridica.py`, os utilitários de indexação e `infra/llm/` exigem um acervo autorizado e configuração de backend. O endereço padrão Ollama é local; apontar para outro host muda essa fronteira.
- **OCR.** Os caminhos comunitários existentes de Tesseract e processamento local continuam como padrão. Os contratos em `core/ocr/` servem a ensaios de política e circuito, fora do roteamento operacional ativo.

Ver a [matriz de capacidades](../capacidades.md) antes de iniciar um perfil.
