# Agente Jurídico OLV Community

**Automação jurídica de código aberto, desenvolvida para a rotina da advocacia.**

O OLV Community reúne ferramentas para organizar informações processuais, preparar documentos, interpretar comunicações judiciais e auxiliar o acompanhamento de prazos. A proposta é reduzir o trabalho repetitivo sem retirar do advogado o controle sobre as decisões jurídicas.

O projeto combina automação por regras, reconhecimento de texto (OCR), inteligência artificial local e interfaces de configuração e comunicação. Cada escritório pode configurar os recursos de que precisa.

> **Estado atual:** edição preliminar de desenvolvimento. Testes direcionados de segurança e configuração aprovados. A instalação integral em ambiente novo e os fluxos com serviços reais ainda não foram homologados. Consulte a [matriz de capacidades](docs/capacidades.md).
>
> **Licença:** GNU GPL versão 3 — [LICENSE](LICENSE).

## Para quem é o OLV Community?

- Advogados autônomos que desejam reduzir tarefas administrativas repetitivas.
- Escritórios que pretendem organizar documentos, audiências e publicações judiciais.
- Estudantes e pesquisadores interessados em automação jurídica.
- Desenvolvedores interessados em adaptar ou contribuir com ferramentas abertas para a advocacia.

Não é necessário conhecer inteligência artificial para entender a proposta. Para instalar e configurar esta versão preliminar, entretanto, é recomendável ter familiaridade básica com o terminal Linux ou contar com apoio técnico.

## O que o sistema pretende resolver?

Imagine três situações comuns na advocacia:

1. Um cliente envia uma fotografia de um documento de identidade. Em vez de transcrever todos os campos manualmente, um fluxo de reconhecimento e organização de dados pode auxiliar a preparação de uma procuração.
2. Chega uma comunicação sobre audiência. Um fluxo de interpretação pode organizar data, horário e demais informações para revisão antes da exportação para o calendário.
3. Uma publicação judicial menciona um prazo. Ferramentas de coleta e regras determinísticas podem auxiliar sua identificação e cálculo, sempre sujeitos à conferência profissional.

Esses exemplos ilustram os objetivos dos módulos existentes, não uma garantia de que todos estejam prontos para produção. Alguns exigem modelos documentais, bases locais ou serviços configurados separadamente.

## Arquitetura geral

```mermaid
flowchart TD
 U[Advogado] --> T[Telegram e ferramentas de linha de comando]
 T --> O[Orquestração]
 O --> D[Documentaristas]
 O --> A[Audiências]
 O --> P[DJEN e prazos]
 O --> B[Bibliotecário Jurídico]
 D --> I[Infraestrutura local: OCR, dados e modelos de linguagem]
 A --> I
 P --> I
 B --> I
```

Diagrama conceitual dos componentes; não representa uma homologação de todas as integrações.

## Conheça os módulos

### 1. Documentaristas — preparação de documentos

Os Documentaristas organizam etapas repetitivas da preparação documental. A edição comunitária preserva os fluxos Cível, Previdenciário e de Petições.

```mermaid
flowchart TD
 A[Documento ou imagem] --> B[Extração de texto e dados]
 B --> C[Organização dos campos]
 C --> D[Conferência profissional]
 D --> E[Aplicação de modelo jurídico]
 E --> F[Documento para revisão final]
```

Uma aplicação típica é aproveitar informações extraídas de documentos de identificação na preparação de procurações, declarações ou contratos.

**O que você precisa:** fornecer modelos genéricos aprovados, compatíveis com os campos esperados. Os modelos operacionais do escritório de origem não acompanham esta candidata. A geração e a conversão documental completas ainda dependem de homologação.

### 2. Documentarista de Audiências

Auxilia a interpretação de informações de audiências e sua organização em eventos de calendário. A prévia permite conferir os dados antes de confirmar o evento; a exportação ICS utiliza eventos confirmados.

```mermaid
flowchart TD
 A[Comunicação de audiência] --> B[Interpretação]
 B --> C[Prévia dos dados]
 C --> D{Informações conferidas?}
 D -->|Não| E[Revisar ou corrigir]
 E --> C
 D -->|Sim| F[Evento confirmado]
 F --> G[Exportação para calendário ICS]
```

O formato ICS permite importar eventos em aplicativos de calendário compatíveis. A demonstração utiliza dados fictícios, sem informações de clientes.

Depois de preparar o ambiente, experimente:

```bash
.venv/bin/python -m audiencias demo
```

A demonstração mostra a interpretação, sem confirmar automaticamente um evento. O processamento de documentos reais, a agenda e o envio externo ainda precisam de homologação no ambiente do usuário.

### 3. DJEN — publicações judiciais

O Diário da Justiça Eletrônico Nacional (DJEN) é uma fonte de comunicações judiciais. O módulo comunitário contém infraestrutura de coleta e processamento dessas informações.

A finalidade é auxiliar o acompanhamento de publicações, organizar informações relevantes e encaminhar situações que exigem análise profissional. A consulta depende de conexão de rede e configuração da pesquisa. O funcionamento com coleta e persistência reais não foi validado nesta candidata. A ferramenta não substitui o acompanhamento oficial das intimações.

### 4. Controladoria e motor de prazos

A Controladoria reúne componentes para organização operacional e tratamento de prazos. Um motor determinístico aplica regras explicitamente definidas, em vez de confiar exclusivamente nas respostas de uma inteligência artificial.

```mermaid
flowchart TD
 A[Publicação ou determinação judicial] --> B[Identificação das informações relevantes]
 B --> C[Aplicação das regras disponíveis]
 C --> D[Resultado preliminar]
 D --> E[Conferência pelo advogado]
```

Feriados locais, suspensões, regras especiais, marcos de intimação e situações atípicas podem alterar a contagem. Nenhum prazo produzido pelo sistema deve ser considerado definitivo sem revisão profissional.

A edição inclui a implementação comunitária, mas não a Controladoria conversacional avançada do ambiente privado.

### 5. Bibliotecário Jurídico

O Bibliotecário é uma infraestrutura de consulta a um acervo jurídico local. Seu objetivo é recuperar trechos relevantes de documentos e normas para auxiliar a elaboração de respostas.

O projeto utiliza o conceito de RAG (*Retrieval-Augmented Generation*, ou geração aumentada por recuperação):

```mermaid
flowchart TD
 A[Pergunta jurídica] --> B[Busca no acervo autorizado]
 B --> C[Recuperação de trechos relevantes]
 C --> D[Modelo de linguagem]
 D --> E[Resposta sujeita a conferência das fontes]
```

O acervo, o dicionário e os índices não acompanham esta candidata. Cada instalação precisa preparar materiais cuja utilização seja autorizada e gerar os respectivos índices. A inferência real ainda não foi homologada nesta versão. Não se trata de uma base de jurisprudência atualizada pronta para uso.

### 6. OCR — reconhecimento de texto

OCR significa reconhecimento óptico de caracteres. É a tecnologia que transforma texto contido em uma imagem em caracteres que o computador consegue tratar.

O OLV Community mantém caminhos de OCR local, incluindo Tesseract. Uma leitura incorreta de nomes, números ou datas pode produzir erros em documentos jurídicos; por isso, a conferência do conteúdo extraído é indispensável.

A política de OCR híbrido, incluindo controles de quota e circuito de falhas, está presente como componente experimental. **Não está conectada ao fluxo operacional ativo e não inclui um novo conector de OCR em nuvem.**

### 7. Orquestrador e Telegram

O orquestrador organiza componentes do sistema e permite utilizar bots configurados para uma instalação. O Telegram pode servir de interface para tarefas, comunicações e envio de documentos em perfis habilitados.

O acesso deve ser limitado a usuários autorizados, com credenciais próprias de cada instalação. O bot de Audiências restringe a entrada a usuários permitidos em conversas privadas. A supervisão e a comunicação reais dos bots ainda exigem validação.

### 8. Dashboard — painel de acompanhamento

O Dashboard é uma interface administrativa opcional, desabilitada por padrão. Requer dependências adicionais, uma base de Controladoria inicializada e autenticação configurada pelo usuário.

O painel recusa acesso sem configuração válida e utiliza escuta local por padrão. Não foi projetado para exposição direta à internet. Consulte o [guia de instalação](docs/instalacao.md) para habilitá-lo.

## Entendendo a inteligência artificial local

Um modelo de linguagem (LLM) é um programa capaz de interpretar e gerar texto. Executá-lo localmente significa que a inferência pode acontecer no computador do usuário, em vez de depender necessariamente de um serviço de IA remoto.

O OLV Community mantém suporte configurável ao Ollama, com endereço local por padrão. Modelos são instalados separadamente; requisitos de memória, desempenho e qualidade variam conforme o modelo e o equipamento.

A inteligência artificial auxilia a interpretação de informações. Regras determinísticas são preferidas nas tarefas críticas em que possam ser aplicadas. A responsabilidade pela avaliação jurídica continua sendo do profissional.

**Local não significa completamente desconectado:** instalação de dependências, Telegram, consultas DJEN e provedores externos opcionais podem envolver comunicação pela internet. O fallback externo fica desabilitado por padrão.

## Filosofia do projeto

- **Automação antes da complexidade:** reduzir trabalho repetitivo sem criar dificuldades operacionais desnecessárias.
- **Determinismo antes da inferência:** privilegiar regras explícitas em cálculos e validações críticas.
- **IA como ferramenta, não como decisor:** auxiliar o advogado sem substituir sua análise.
- **Humano no circuito:** encaminhar informações ambíguas ou incompletas para conferência.
- **Privacidade por padrão:** separar código, configurações e dados da operação.
- **Modularidade honesta:** documentar o que existe, o que está em avaliação e o que ainda não está pronto.

## Instalação: primeiros passos

Esta edição foi preparada para Linux, com Python 3.10 ou superior como requisito de código. Recomenda-se começar em ambiente descartável, sem documentos reais de clientes.

### Passo 1 — Obter o código

Abra o terminal e execute:

```bash
git clone --no-tags --single-branch --branch main https://github.com/Utilzaum/olv-community.git
cd olv-community
```

### Passo 2 — Verificar o ambiente

```bash
bash install.sh --check
```

A pré-verificação analisa requisitos básicos sem conectar à rede.

### Passo 3 — Instalar as dependências

```bash
bash install.sh
```

O instalador cria um ambiente virtual Python e obtém dependências. Esta etapa utiliza internet. OCR e conversão documental podem exigir Tesseract e LibreOffice; a IA local pode exigir Ollama e modelos instalados separadamente. A instalação integral com todas as versões fixadas ainda precisa de homologação.

### Passo 4 — Configurar sua instalação

```bash
./olv setup
```

O assistente prepara a configuração local, permitindo informar parâmetros e credenciais necessários aos perfis escolhidos. Não envie arquivos de configuração privada ao GitHub.

### Passo 5 — Executar o diagnóstico

```bash
./olv doctor
```

O diagnóstico ajuda a identificar dependências, executáveis e configurações ausentes. Por padrão, não executa sondas HTTP. A opção `--network` habilita verificações de rede explicitamente.

Consulte o [guia completo de instalação e configuração](docs/instalacao.md) antes de habilitar serviços ou utilizar dados reais.

## Privacidade, segurança e sigilo profissional

O repositório público disponibiliza código e documentação, não a base operacional do escritório que originou o projeto.

Mantenha fora do Git documentos de clientes, processos, planilhas operacionais, bancos de dados, índices privados, agendas, tokens, senhas, arquivos `.env`, backups, registros com dados pessoais e modelos documentais particulares.

A exclusão via `.gitignore` auxilia na organização, mas não substitui a inspeção dos arquivos antes de publicar. A proteção contra exposição de tokens nos logs cobre os pontos instrumentados; não é uma garantia absoluta de ausência de informações sensíveis.

Avalie o tratamento de dados e o sigilo profissional antes de ativar Telegram ou serviços externos. Use exemplos sintéticos para testes e não exponha o Dashboard diretamente à internet.

Consulte a [política de segurança](SECURITY.md) e os protocolos de [segurança](docs/protocolos/OLV-SEC-01.md) e [versionamento](docs/protocolos/OLV-GIT-01.md).

## O que está disponível e o que ainda está em desenvolvimento?

| Área | Situação nesta candidata |
|---|---|
| Instalador, setup e doctor | Preservados; verificações direcionadas realizadas |
| Audiências | Demonstração fictícia, prévia e autorização verificadas |
| Dashboard | Autenticação e escuta local verificadas no recorte |
| Documentaristas | Código disponível; modelos genéricos necessários |
| DJEN e Controladoria | Implementação preservada; fluxos reais não homologados |
| Bibliotecário e LLM | Infraestrutura disponível; acervo e inferência precisam de validação |
| OCR híbrido | Experimental; fora do roteamento ativo |
| Hermes privado | Não integra esta edição |

A candidata foi publicada após saneamento do histórico comunitário e validação da recuperação do conteúdo versionado. Foram reaproveitados 14 testes direcionados aprovados. Esses resultados não equivalem à homologação integral para produção. A remoção de objetos do histórico atual não garante a eliminação de cópias anteriores.

## Community e edição privada

O OLV Community é a edição pública e adaptável da plataforma. O ambiente privado de origem possui integrações e configurações específicas que não são distribuídas aqui, incluindo o Hermes privado e a Controladoria conversacional avançada. A edição comunitária não exige acesso a esses repositórios.

## Documentação e próximos passos

- [Guia de instalação e configuração](docs/instalacao.md)
- [Documentação dos módulos](docs/modulos/README.md)
- [Matriz de capacidades e limitações](docs/capacidades.md)
- [Histórico de alterações](CHANGELOG.md)
- [Roadmap](ROADMAP.md)
- [Segurança](SECURITY.md)
- [Como contribuir](CONTRIBUTING.md)

As próximas prioridades técnicas são homologar a instalação limpa, fornecer modelos genéricos autorizados, validar os fluxos de Audiências e DJEN com dados fictícios e consolidar o acervo e as integrações locais de IA.

## Como contribuir

Advogados e desenvolvedores podem contribuir com documentação, testes sintéticos, melhorias de acessibilidade, correções e propostas de funcionalidades.

Abra uma issue ou prepare uma contribuição em um fork, com testes e documentação quando aplicável. Nunca inclua dados de clientes, credenciais ou materiais cuja distribuição não esteja autorizada. Para questões de segurança, siga o procedimento descrito em [SECURITY.md](SECURITY.md).

## Licença

O OLV Community é disponibilizado sob a GNU General Public License, versão 3. Consulte [LICENSE](LICENSE) para os termos completos. Materiais complementares e componentes de terceiros devem respeitar seus próprios direitos e condições de utilização.

---

**OLV Community — tecnologia para apoiar a advocacia, com autonomia, responsabilidade e revisão profissional.**
