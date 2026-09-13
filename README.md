# ⚖️ Agente Jurídico OLV Community

Toolkit modular de automação jurídica desenvolvido para apoiar a rotina de um escritório de advocacia, combinando automação determinística, Inteligência Artificial local, OCR, processamento de documentos, monitoramento de publicações e integração com Telegram.

O projeto é desenvolvido para uso prático em ambiente de escritório, com prioridade para simplicidade operacional, processamento local e separação entre o código da plataforma e os dados privados da operação.

> **Status:** desenvolvimento ativo.
> **Licença:** GPL-3.0 — veja [Licença](#licença) abaixo.

## O que é este repositório

Este repositório contém a infraestrutura de software, exemplos, documentação e componentes **públicos** do Agente Jurídico OLV — um toolkit de automação jurídica de código aberto.

A operação real do escritório que originou este projeto utiliza dados, configurações e componentes avançados mantidos em repositórios privados. Bases de processos, documentos de clientes, credenciais, bancos operacionais e demais dados sensíveis não fazem parte da distribuição pública.

Este repositório é destinado a:
- Advogados e desenvolvedores que desejam instalar e adaptar a plataforma
- Contribuidores que queiram estender os componentes existentes
- Referência técnica sobre arquitetura de automação jurídica

## Visão geral dos componentes

O Agente Jurídico OLV reúne componentes especializados para automatizar tarefas repetitivas da atividade jurídica.

### Componentes implementados (Community)

- **OCR e processamento de documentos** — Tesseract + OpenCV para leitura de imagens e PDFs
- **Documentarista** — automação estruturada de geração de peças jurídicas (procuração, contrato de honorários, declaração de hipossuficiência)
- **Documentarista de Audiências** — OCR e normalização de dados de audiência, geração de calendários `.ics`
- **Documentarista Previdenciário** — processamento especializado de documentação previdenciária (INSS)
- **Biblioteca de Petições** — esqueletos estruturados de peças jurídicas por rito (CPC, CLT, Juizados)
- **Motor de prazos determinístico** — cálculo de prazos processuais baseado em regras explícitas (CPC, CLT, CPP, Juizados)
- **DJEN** — captura e processamento de publicações do Diário da Justiça Eletrônico Nacional
- **Biblioteca Jurídica local** — RAG jurídico em desenvolvimento com legislação e jurisprudência local
- **Integração Telegram** — interface operacional para bots e notificações
- **Ollama local** — suporte para execução de modelos de linguagem localmente (Qwen, Gemma, GLM-OCR, LLaVA)
- **SQLite** — persistência local de dados processuais, tarefas, configurações

### Componentes NÃO inclusos nesta distribuição

- **Hermes Agent/Gateway** — orquestração avançada com IA generativa, triagem de processos, sugestões estratégicas. Mantido em repositório privado.
- **Controladoria automatizada** — integração de Hermes com planilha operacional, notificações de prazos críticos, análise de processos estratégicos. Requer Hermes.
- **Automação integrada de petições** — agente de redação de petições em tempo real baseado em histórico do escritório. Mantido em repositório privado.

## Arquitetura

```
              INTERFACE
               TELEGRAM
                  │
   ┌──────────────┼──────────────┐
   ▼              ▼              ▼
BOTS          SCRIPTS      CLI/LAUNCHER
   │              │              │
   ├── OCR         ├── DJEN      ├── setup
   ├── Audiências  ├── Índices   ├── doctor
   ├── Previdenc.  └── Agendas   └── utilities
   └── Alertas
                  │
                  ▼
           INFRAESTRUTURA
      ┌───────────┼───────────┐
      ▼           ▼           ▼
   SQLite       Ollama    Biblioteca Jurídica
   (local)    (local)      (local)
```

A arquitetura é modular. Os componentes podem evoluir independentemente desde que preservem os contratos definidos pela infraestrutura.

## Documentarista

O Documentarista automatiza etapas estruturadas da preparação documental.

**Fluxo geral:**

```
Documento/Imagem
       │
       ▼
    OCR
       │
       ▼
Extração de dados
       │
       ▼
  Validação
       │
       ▼
  Template
       │
       ▼
 Documento final
```

### Modelos implementados

- Procurações
- Contratos de honorários
- Declarações de hipossuficiência
- Documentos previdenciários (procuração, declaração, contrato, renúncia ao teto)

Os templates são mantidos em `services/templates/` separados da lógica de processamento.

## Motor de prazos determinístico

O projeto possui um motor determinístico para identificação e cálculo de prazos processuais.

**Lógica:**
1. Identificação da determinação jurídica
2. Identificação do prazo expressamente indicado
3. Identificação do regime processual (CPC, CLT, CPP, Juizados Especiais)
4. Aplicação de regra previamente definida
5. Cálculo da data-limite
6. Retorno para revisão humana em casos ambíguos

**Regras cobertas:**
- Código de Processo Civil (CPC)
- Consolidação das Leis de Trabalho (CLT)
- Código de Processo Penal (CPP)
- Lei dos Juizados Especiais

### Limitações documentadas

O motor **não pretende representar integralmente o sistema de prazos do Poder Judiciário**. Questões como:

- Feriados locais específicos
- Suspensões processuais particulares
- Prazos horários
- Situações processuais atípicas ou mistas

Podem exigir revisão humana. **Um prazo calculado automaticamente deve ser tratado como resultado operacional sujeito à conferência profissional**, e não como decisão jurídica autônoma.

## DJEN — Diário da Justiça Eletrônico Nacional

O módulo DJEN realiza captura e processamento de publicações.

**Fluxo:**
```
Publicação DJEN
       │
       ▼
   Coleta
       │
       ▼
Normalização
       │
       ▼
Identificação do processo
       │
       ▼
Análise de determinação
       │
       ▼
Identificação de prazo
       │
       ▼
Cálculo/Revisão
```

A automação não pressupõe que toda publicação contenha um prazo determinável. Quando a informação é insuficiente, o caso é encaminhado para revisão.

## Biblioteca Jurídica

Infraestrutura para biblioteca jurídica local com:

- Legislação processual e material
- Contexto normativo
- Recuperação de conteúdo por busca semântica (RAG)

**Status:** RAG em evolução. Funcional para consultas urgentes, mas ainda não substitui consulta às fontes oficiais para análise de jurisprudência atualizada.

## Inteligência Artificial local

O projeto utiliza modelos locais através do Ollama, com separação entre funções:

```
Modelos LLM (Ollama)
       │
       ├── Interpretação de texto
       ├── Organização de informações
       ├── Extração auxiliar
       └── Interação natural

Regras determinísticas
       │
       ├── Validação de prazos
       ├── Cálculo processual
       ├── Classificação
       └── Barreiras de segurança
```

**Princípio:** IA não deve ser fonte única para decisões críticas. Tarefas relacionadas a prazos processuais devem privilegiar regras determinísticas e validação humana.

## OCR

O projeto utiliza OCR para processamento de documentos e imagens via:

- Tesseract OCR
- Modelos especializados de OCR (ex: GLM-OCR)
- Processamento de PDF nativo
- Processamento de imagem (OpenCV)

OCR é tratado como etapa de extração — não como garantia de 100% de acurácia. Sempre requer validação.

## Telegram

Telegram é interface operacional principal para:

- Recebimento de documentos
- Inicialização de fluxos
- Consulta de informações
- Recebimento de notificações
- Acompanhamento de tarefas
- Alertas de prazo

## Tecnologias

Principais tecnologias utilizadas:

- **Python 3.10+**
- **SQLite** — persistência local
- **Ollama** — execução de modelos locais
- **Telegram Bot API** — interface operacional
- **Tesseract OCR** — reconhecimento óptico de caracteres
- **python-docx** — geração de documentos Word
- **OpenCV** — processamento de imagem
- **ChromaDB / BM25** — indexação e busca vetorial
- **requests/httpx** — HTTP
- **click/typer** — interface CLI

## Privacidade e proteção de dados

O repositório público contém o código, mas **não contém a base operacional do escritório**.

Devem permanecer fora do repositório público:

- Bancos SQLite com dados de processos
- Planilhas da Controladoria
- Documentos de clientes
- Procurações, contratos, PDFs processuais
- Agendas, logs com dados pessoais
- Modelos locais de IA
- Bancos vetoriais operacionais
- Credenciais, tokens, `.env`
- Backups

O `.gitignore` contém regras para evitar o versionamento desses dados. **Entretanto, não é uma barreira de segurança absoluta.** Antes de qualquer publicação, verifique:

```bash
git status
git ls-files
```

para garantir que nenhum dado sensível foi indexado.

## Segurança operacional

O projeto adota:

- Processamento local (zero dados em nuvem, por padrão)
- Separação entre código e dados operacionais
- Variáveis de ambiente para credenciais (nunca em git)
- Exclusão de dados sensíveis do Git
- Revisão humana em fluxos críticos
- Regras determinísticas para cálculos sensíveis
- Registros de execução auditáveis
- Arquitetura modular
- Redução de dependência de serviços externos

**Nunca publique:**
```
.env
tokens/chaves de API
senhas
bancos de dados
planilhas operacionais
documentos de clientes
backups
logs com dados pessoais
```

O fato de o código ser público não significa que os dados processados sejam públicos.

## Instalação

O projeto foi desenvolvido para **Linux** (Debian/Ubuntu).

### Pré-requisitos

- Python 3.10+
- curl, git
- Tesseract OCR
- LibreOffice (para conversão PDF)
- Ollama (opcional, mas recomendado para IA local)

### Passos

Clone o repositório:

```bash
git clone https://github.com/Utilzaum/olv-community.git
cd olv-community
```

Execute o instalador:

```bash
bash install.sh
```

O script irá:
1. Validar sistema operacional e dependências
2. Criar ambiente virtual Python
3. Instalar PyTorch (CPU)
4. Instalar dependências do projeto
5. Executar diagnóstico (`olv doctor`)

Configure o projeto:

```bash
./olv setup
```

Execute diagnóstico (sempre que necessário):

```bash
./olv doctor
```

## Estrutura do projeto

```
olv-community/
├── core/                    # Núcleo dos agentes jurídicos
├── services/
│   ├── templates/          # Templates de documentos
│   └── ...
├── orchestrator/           # Orquestração (não inclui Hermes)
├── infra/                  # Infraestrutura, persistência, LLM
├── telegram_formatter/     # Formatação de mensagens Telegram
├── dicionario/             # Recursos de linguagem jurídica
├── leis_html/              # Legislação processada
├── biblioteca_peticoes/    # Esqueletos de petições por rito
├── audiencias/             # Processamento de audiências
├── bots/                   # Bots Telegram especializados
├── scripts/                # Rotinas operacionais
├── config/                 # Configurações padrão
├── logs/                   # Registros de execução
├── install.sh              # Instalador automático
├── requirements.txt        # Dependências Python
└── olv                     # Launcher CLI
```

Dados operacionais, bancos, documentos de clientes e backups não fazem parte da estrutura pública.

## Configuração

Após instalação, configure:

1. **Variáveis de ambiente** (`.env`, não versionado):
   ```bash
   TELEGRAM_TOKEN=seu_token_aqui
   OLV_ESCRITORIO=Nome do Escritório
   OLV_OAB=123456
   OLLAMA_HOST=http://localhost:11434
   ```

2. **Templates** em `services/templates/` conforme suas peças jurídicas padrão

3. **Dicionário jurídico** em `dicionario/` para RAG local

4. **Configurações gerais** em `config/`

## Filosofia do projeto

### Automação antes de complexidade

Automatizar o que é repetitivo sem transformar a rotina do escritório em uma operação excessivamente complexa.

### Determinismo antes de inferência

Sempre que uma tarefa crítica puder ser resolvida por regra determinística, a regra deve prevalecer sobre uma inferência de modelo de linguagem.

### IA como ferramenta, não como decisor

A Inteligência Artificial auxilia na interpretação, organização e interação, mas não deve ser tratada como fonte autônoma de verdade jurídica.

### Humano no circuito

Situações ambíguas ou que não possam ser resolvidas com segurança devem retornar para revisão profissional.

### Privacidade por padrão

Dados operacionais do escritório permanecem separados do código público e processados localmente.

### Modularidade honesta

Os agentes e serviços devem poder evoluir sem transformar o núcleo do sistema em um componente monolítico. Quando algo não está pronto, não prometemos.

## Roadmap

### Implementado

- Arquitetura modular de bots e agentes
- Integração Telegram
- Documentarista (geral, audiências, previdenciário)
- OCR com Tesseract
- Biblioteca de Petições (esqueletos)
- Motor determinístico de prazos
- DJEN com normalização
- Biblioteca Jurídica local (RAG)
- SQLite com persistência
- CLI com `setup` e `doctor`
- Instalador automático Linux

### Em evolução

- Melhorias no RAG jurídico
- Expansão do motor de prazos (mais ritos)
- Parsers especializados para tribunais
- Novos agentes documentais
- Melhorias na interface Telegram

### Futuras possibilidades

- Dashboard administrativo
- Novos bots especializados
- Integração com APIs de tribunais
- Suporte a Windows (via Docker ou instalador separado)
- Expansão de templates e schemas

## Como contribuir

Contribuições são bem-vindas! Por favor:

1. **Abra uma issue** descrevendo o que você quer fazer
2. **Fork e crie uma branch** com um nome descritivo (`feature/seu-feature`)
3. **Mantenha a modularidade** — não quebre o contrato entre componentes
4. **Adicione testes** para funcionalidades novas, especialmente motor de prazos
5. **Documente** sua mudança no código e no README se necessário
6. **Abra um PR** com uma descrição clara

### Diretrizes de código

- Segue filosofia do projeto: determinismo antes de inferência
- Nunca comita dados sensíveis (mesmo sem querer)
- Prioriza clareza sobre elegância
- Valida entrada do usuário
- Retorna para revisão humana em ambiguidade

Veja [CONTRIBUTING.md](./CONTRIBUTING.md) para mais detalhes.

## Licença

Este projeto é disponibilizado sob a **Licença Pública Geral GNU v3.0 (GPL-3.0)**.

Isso significa que você é livre para:

- ✅ Usar, modificar e distribuir este código
- ✅ Criar forks e versões derivadas
- ✅ Usar comercialmente

**Contanto que você:**

- ⚖️ Mantenha a licença GPL-3.0 em qualquer versão derivada
- 📝 Dê crédito aos autores originais (veja seção abaixo)
- 📖 Distribua o código-fonte, não apenas binários, se distribuir modificações

Para mais informações, leia o arquivo [LICENSE](./LICENSE).

## Créditos e atribuição

© 2026 Raphael Vitor Aragão de Oliveira e OLV Community Contributors.

Este repositório foi originado a partir do trabalho desenvolvido no **Agente Jurídico OLV** (versão privada operacional do escritório Oliveira Advocacia, Nilópolis/RJ).

A versão pública Community é uma distribuição aberta deste projeto, com componentes principais e exemplos, destinada a advogados e desenvolvedores que desejam instalar, adaptar e estender a plataforma.

### Componentes privados

Alguns componentes utilizados na operação do escritório original não fazem parte desta distribuição:

- **Hermes Agent/Gateway** — orquestração com IA generativa
- **Controladoria automatizada** — integração com sistema de gestão
- **Agente de petições** — redação automática baseada em padrões do escritório

Se você está desenvolvendo extensões ou melhorias para o Community, considere publicar sob GPL-3.0 também. Se tiver interesse em componentes avançados ou em consultoria sobre implementação, entre em contato.

## Responsabilidade profissional

O Agente Jurídico OLV é uma ferramenta de automação e auxílio operacional.

**Os resultados produzidos pelo sistema devem ser conferidos pelo profissional responsável antes de serem utilizados em atividade jurídica.**

Este projeto **não fornece aconselhamento jurídico autônomo** e **não substitui:**

- Análise profissional e julgamento jurídico
- Consulta à legislação vigente e jurisprudência aplicável
- Conferência de publicações e movimentações processuais
- Verificação de prazos processuais
- Revisão de documentos antes de protocolo
- Tomada de decisões processuais e estratégicas

**A responsabilidade pela corretude jurídica permanece com o profissional.**

## Contato e suporte

Para dúvidas sobre contribuição, issue ou melhorias:

- Abra uma issue neste repositório
- Consulte a seção [Como contribuir](#como-contribuir)

Para consultoria, implementação privada ou componentes avançados:

- Entre em contato com o autor original

## Histórico

O projeto evoluiu a partir da necessidade prática de automação num escritório pequeno, com foco em:
- Redução de tarefas repetitivas
- Manutenção de soberania de dados (processamento local)
- Cumprimento de LGPD
- Modularidade para evolução independente

A versão Community (código aberto) é um reflexo dessa evolução, com componentes principais disponíveis para a comunidade jurídica de tecnologia.

---

**Última atualização:** 2026-09-13
