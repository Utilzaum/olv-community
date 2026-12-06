# Instalação e configuração

A edição Community usa Linux, Python 3.10 ou superior como requisito de código, ambiente `.venv` e dependências listadas em `requirements.txt`. A compatibilidade da instalação limpa de todas as versões fixadas ainda depende de validação. Para OCR de imagens, instale Tesseract com os idiomas do seu perfil. Para conversão documental, configure LibreOffice. Ollama é um serviço local opcional, com modelos instalados separadamente.

1. Rode `bash install.sh --check` para verificar estrutura e comandos básicos sem conectar à rede.
2. Rode `bash install.sh` em ambiente descartável para criar `.venv` e instalar dependências. Há downloads do PyPI e, conforme instalador, do índice de PyTorch CPU.
3. Use `./olv setup` para criar ou atualizar `.env` com modo 0600. O [exemplo inerte](../.env.example) identifica opções. A configuração documental de exemplo em [config](../config/identidade_documental.example.json) tem campos vazios. Preencha a cópia local `config/identidade_documental.json` apenas quando necessário.
4. Use `./olv doctor` para diagnóstico sem sondas HTTP. `./olv doctor --network` autoriza sondas para Ollama e DJEN. Falhas por dependências, dados ou executáveis ausentes indicam o que precisa ser instalado no perfil. A existência de um índice não certifica seu conteúdo.
5. Para Dashboard, instale as dependências opcionais com `.venv/bin/python -m pip install -r requirements-dashboard.txt`, configure a senha em setup e inicie na raiz com `.venv/bin/python -m streamlit run dashboard.py --server.address 127.0.0.1`. Sem verificador válido, o painel recusa acesso antes de consultar o repositório. O Dashboard depende de uma base de Controladoria inicializada. O modo local não foi projetado como serviço público.

Quando houver uma configuração herdada do processo, o carregador a preserva. Remova também o valor herdado e reinicie o processo autorizado se quiser desabilitar um perfil. Use comandos de serviço somente no ambiente ao qual se destinam.

## Configuração por perfil

| Perfil | Dependência e limite |
|---|---|
| Telegram | Tokens por bot e allowlist por instalação. Tráfego externo quando houver polling ou envio. |
| DJEN | Configuração central da URL e identificação da pesquisa. Consultar e persistir apenas no ambiente autorizado. |
| OCR e documentos | Leitura local por padrão. Templates jurídicos aprovados, identidade e armazenamento são fornecidos em separado. |
| Bibliotecário | Ollama e acervo versionado/licenciado por instalação. Índices são gerados localmente e precisam de validação. |
| IA externa | Fallback desabilitado por padrão. Habilitação e autorização próprias para o provedor, inclusive quanto aos dados enviados. |

Ver [matriz de capacidades](capacidades.md) e [segurança](../SECURITY.md).
