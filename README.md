# ⚖️ Agente Jurídico OLV

Plataforma modular de automação jurídica desenvolvida para apoiar a rotina de um escritório de advocacia, combinando automação determinística, Inteligência Artificial local, OCR, processamento de documentos, monitoramento de publicações e integração com Telegram.

O projeto é desenvolvido para uso prático em ambiente de escritório, com prioridade para simplicidade operacional, processamento local e separação entre o código da plataforma e os dados privados da operação.

> **Status:** desenvolvimento ativo.

## Escopo deste repositório

Este repositório contém a infraestrutura de software, exemplos, documentação e componentes públicos do Agente Jurídico OLV.

A operação real do escritório utiliza dados e configurações mantidos fora deste repositório. Bases de processos, documentos de clientes, credenciais, bancos operacionais, planilhas de controle e demais dados de produção não fazem parte da distribuição pública.

O código publicado deve ser entendido como uma representação técnica da plataforma, e não como uma cópia integral do ambiente operacional do escritório.

## Visão geral

O Agente Jurídico OLV reúne componentes especializados para automatizar tarefas repetitivas da atividade jurídica sem transformar o escritório em uma operação excessivamente complexa.

A arquitetura atual combina:

- Agente Jurídico OLV;
- Hermes Agent/Gateway como camada de orquestração;
- Telegram como interface operacional;
- Ollama para execução de modelos locais;
- OCR e processamento de documentos;
- DJEN para captura e processamento de publicações;
- Controladoria para acompanhamento operacional;
- motor determinístico para identificação e cálculo de determinados prazos;
- biblioteca jurídica;
- geração estruturada de documentos;
- módulos especializados para audiências e previdenciário.

O projeto **não pretende substituir a análise jurídica profissional**. A automação funciona como camada de apoio, mantendo sob responsabilidade humana a interpretação dos fatos, definição da estratégia, validação de documentos e tomada de decisões jurídicas.

## Arquitetura

```text
                         INTERFACE
                          TELEGRAM
                             │
                             ▼
                  HERMES AGENT / GATEWAY
                             │
              ┌──────────────┼──────────────┐
              ▼              ▼              ▼
           AGENTES      CONTROLADORIA    SERVIÇOS
              │              │              │
              ├── Documentarista
              ├── Audiências
              ├── Previdenciário
              └── Biblioteca Jurídica
                             │
                             ▼
                      INFRAESTRUTURA
                 ┌───────────┼───────────┐
                 ▼           ▼           ▼
              SQLite       Ollama    Biblioteca Jurídica
```

A arquitetura é modular. Os componentes podem evoluir independentemente desde que preservem os contratos definidos pela infraestrutura.

## Hermes Agent / Gateway

O Hermes Agent/Gateway funciona como camada de orquestração da operação.

Ele pode centralizar:

- execução de agentes;
- gerenciamento de tarefas;
- integração com ferramentas;
- comunicação com Telegram;
- execução programada de rotinas;
- automações recorrentes;
- integração com scripts locais;
- encaminhamento de tarefas para componentes especializados.

O Hermes **não é fonte de verdade jurídica**.

Quando uma tarefa depende de informação processual, banco de dados, publicação, documento ou regra determinística, a informação deve ser obtida da fonte correspondente.

A IA pode auxiliar na interpretação e organização das informações, mas não substitui fontes de dados nem mecanismos determinísticos.

## Agente Jurídico OLV

O núcleo do projeto concentra componentes utilizados na automação da atividade jurídica.

Entre as funções desenvolvidas estão:

- processamento de documentos;
- OCR;
- extração estruturada de informações;
- geração de documentos;
- integração com Telegram;
- controle operacional;
- acesso à biblioteca jurídica;
- integração com a Controladoria;
- integração com o DJEN;
- processamento de prazos;
- automações recorrentes.

O projeto é concebido prioritariamente para a realidade de um escritório pequeno, no qual o advogado precisa reduzir tarefas repetitivas sem criar uma estrutura operacional desnecessariamente complexa.

## Documentarista

O Documentarista automatiza etapas estruturadas da preparação documental.

Fluxo geral:

```text
Documento
   │
   ▼
OCR / Leitura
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

A infraestrutura contempla documentos como:

- procurações;
- contratos de honorários;
- declarações de hipossuficiência;
- juntadas;
- petições;
- documentos previdenciários.

Os templates são mantidos separados da lógica de processamento.

## Documentarista de Audiências

Módulo destinado ao processamento e organização de informações relacionadas a audiências.

Inclui infraestrutura para:

- recebimento de documentos;
- OCR;
- extração de dados;
- normalização;
- revisão;
- geração de arquivos `.ics`;
- organização da agenda;
- notificações.

A revisão humana permanece como barreira antes da confirmação definitiva das informações extraídas automaticamente.

## Documentarista Previdenciário

Módulo especializado no processamento inicial de documentos previdenciários.

```text
Documento / Foto
       │
       ▼
      OCR
       │
       ▼
Extração de informações
       │
       ▼
Revisão humana
       │
       ▼
Confirmação
       │
       ▼
Geração dos documentos
```

A infraestrutura contempla documentos como:

- procuração;
- declaração de hipossuficiência;
- contrato de honorários;
- renúncia ao teto do Juizado.

## DJEN

O módulo DJEN realiza a captura e o processamento de publicações do Diário da Justiça Eletrônico Nacional.

Fluxo geral:

```text
DJEN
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
Controladoria
 │
 ▼
Análise de determinação
 │
 ▼
Identificação de prazo
 │
 ▼
Cálculo ou revisão
```

O sistema pode alimentar a Controladoria a partir das publicações processadas.

A automação não pressupõe que toda publicação contenha um prazo automaticamente determinável. Quando a informação é insuficiente, ambígua ou incompatível com uma regra segura, o caso é encaminhado para revisão.

## Motor de prazos

O projeto possui um motor determinístico para identificação e cálculo de determinados prazos processuais.

A lógica prioriza:

1. identificação da determinação;
2. identificação do prazo expressamente indicado;
3. identificação do regime processual;
4. aplicação de regra jurídica previamente definida;
5. cálculo da data;
6. revisão quando houver ambiguidade ou insuficiência de informação.

O motor contempla regras específicas para situações processuais previamente mapeadas, incluindo hipóteses de:

- CPC;
- CLT;
- CPP;
- Juizados Especiais.

### Limitações

O motor **não pretende representar integralmente o sistema de prazos do Poder Judiciário brasileiro**.

Questões como feriados locais, suspensões específicas, particularidades procedimentais, múltiplos prazos, prazos horários e situações processuais atípicas podem exigir revisão humana.

Assim, um prazo calculado automaticamente deve ser tratado como **resultado operacional sujeito à conferência profissional**, e não como decisão jurídica autônoma.

## Controladoria Jurídica

A Controladoria concentra o acompanhamento operacional dos processos.

Entre os recursos desenvolvidos estão:

- integração com publicações;
- histórico de movimentações;
- identificação de processos sem movimentação;
- radar de acompanhamento;
- prioridades;
- diligências;
- prazos;
- auditoria;
- notificações;
- integração com Telegram.

A Controladoria utiliza uma **planilha operacional como interface de trabalho**, mantendo a complexidade de infraestrutura separada da visualização utilizada no escritório.

A intenção não é transformar a Controladoria em um ERP jurídico.

## Biblioteca Jurídica

O projeto possui infraestrutura para uma biblioteca jurídica local.

Ela pode ser utilizada como fonte auxiliar para:

- legislação;
- consultas jurídicas;
- contextualização;
- recuperação de conteúdo;
- futura implementação de RAG jurídico;
- apoio aos agentes especializados.

A biblioteca não substitui a consulta às fontes oficiais quando atualização normativa ou jurisprudencial for relevante.

## Inteligência Artificial local

O projeto utiliza modelos locais através do Ollama e pode integrar diferentes modelos conforme a função desempenhada.

A arquitetura separa funções distintas:

```text
Modelo de linguagem
       │
       ├── interpretação
       ├── organização
       ├── extração auxiliar
       └── interação

Regras determinísticas
       │
       ├── validação
       ├── cálculo
       ├── classificação
       └── barreiras de segurança
```

A IA não deve ser utilizada como fonte única para decisões críticas.

Em especial, tarefas relacionadas a prazos processuais devem privilegiar regras determinísticas e validação humana.

## OCR

O projeto utiliza OCR para processamento de documentos e imagens.

A infraestrutura permite integração com ferramentas como:

- Tesseract;
- modelos especializados de OCR;
- parsers próprios;
- processamento de PDF;
- processamento de imagens.

O OCR é tratado como etapa de extração, e não como garantia de que todos os dados extraídos estejam corretos.

## Telegram

O Telegram é uma das principais interfaces operacionais do projeto.

Por meio dele, os agentes podem:

- receber documentos;
- iniciar fluxos;
- consultar informações;
- receber notificações;
- acompanhar tarefas;
- interagir com o sistema;
- receber alertas da Controladoria.

O Telegram também pode ser utilizado pelo Hermes Agent/Gateway para entrega de resultados e execução de rotinas automatizadas.

## Privacidade e proteção de dados

O repositório público contém o código da plataforma, mas **não deve conter a base operacional do escritório**.

Devem permanecer fora do repositório público:

- bancos SQLite;
- planilhas da Controladoria;
- documentos de clientes;
- procurações;
- contratos produzidos;
- PDFs processuais;
- agendas;
- logs com dados pessoais;
- backups;
- modelos locais de IA;
- banco vetorial operacional;
- arquivos temporários;
- credenciais.

O `.gitignore` possui regras destinadas a impedir o versionamento desses dados.

O `.gitignore`, entretanto, **não é uma barreira de segurança absoluta**. Antes de qualquer publicação, o operador deve verificar o conteúdo do índice Git e os arquivos que serão enviados.

## Segurança operacional

O projeto adota, sempre que possível:

- processamento local;
- separação entre código e dados;
- variáveis de ambiente para credenciais;
- exclusão de dados operacionais do Git;
- revisão humana em fluxos críticos;
- regras determinísticas para cálculos sensíveis;
- registros de execução;
- arquitetura modular;
- redução da dependência de serviços externos.

Nenhuma dessas medidas elimina a necessidade de configuração segura do ambiente de produção.

Nunca publique:

```text
.env
tokens
API keys
senhas
bancos de dados
planilhas operacionais
documentos de clientes
backups
logs contendo dados pessoais
```

O fato de o código ser público não significa que os dados processados pelo sistema sejam públicos.

## Estrutura principal

```text
olv-community/
├── audiencias/
│   └── processamento e automação de audiências
├── biblioteca_peticoes/
│   └── estruturas documentais
├── core/
│   └── núcleo dos agentes e serviços jurídicos
├── dicionario/
│   └── recursos de linguagem jurídica
├── infra/
│   └── infraestrutura, persistência e integração com LLM
├── leis_html/
│   └── fontes legislativas processadas
├── orchestrator/
│   └── orquestração e Controladoria
├── schemas/
│   └── estruturas de dados
├── scripts/
│   └── rotinas operacionais e automações
├── services/
│   └── serviços e templates
├── telegram_formatter/
│   └── formatação das interações
└── bots/
    └── componentes de bots especializados
```

Dados operacionais, bancos, documentos de clientes, backups, modelos locais e outros artefatos privados não fazem parte da estrutura pública do repositório.

## Tecnologias

Principais tecnologias utilizadas:

- Python;
- SQLite;
- Ollama;
- Hermes Agent/Gateway;
- Telegram Bot API;
- Tesseract OCR;
- processamento de PDF;
- python-docx;
- OpenCV;
- ChromaDB;
- BM25;
- Git/GitHub.

A composição exata dos modelos locais pode variar conforme a máquina e a finalidade do agente.

## Instalação

O projeto foi desenvolvido inicialmente para ambiente Linux.

Clone o repositório:

```bash
git clone https://github.com/Utilzaum/agente-juridico-olv.git
cd agente-juridico-olv
```

Crie o ambiente virtual:

```bash
python3 -m venv venv
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

Configure as variáveis de ambiente localmente.

O arquivo `.env` não deve ser versionado.

Dependências externas, como Ollama e Hermes Agent/Gateway, devem ser instaladas e configuradas separadamente conforme o ambiente de execução.

> **Nota:** o procedimento acima prepara o código para desenvolvimento. A configuração completa do ambiente de produção não faz parte deste repositório público.

## Configuração de IA local

A infraestrutura de LLM utiliza o Ollama como uma das interfaces de execução local.

Os modelos utilizados não são armazenados no repositório.

O operador deve instalar localmente os modelos necessários e configurar os agentes de acordo com a capacidade do hardware.

Modelos diferentes podem ser utilizados para:

- orquestração;
- extração;
- biblioteca jurídica;
- OCR;
- tarefas auxiliares.

A escolha do modelo não altera a necessidade de validação das operações juridicamente sensíveis.

## Execução operacional

Algumas rotinas podem ser executadas diretamente por scripts locais ou agendadas através do Hermes Gateway.

Exemplos:

```text
DJEN
 │
 └── coleta
      └── normalização
           └── Controladoria

Controladoria
 │
 └── radar diário
      └── Telegram

Publicações
 │
 └── processamento de prazos
      └── cálculo ou revisão
```

A configuração de produção não é reproduzida integralmente neste README porque depende do ambiente privado do escritório.

## Roadmap

### Implementado

- arquitetura modular do Agente Jurídico;
- integração Telegram;
- Hermes Agent/Gateway;
- integração com Ollama;
- Documentarista;
- OCR;
- Documentarista de Audiências;
- Documentarista Previdenciário;
- Biblioteca de Petições;
- Biblioteca Jurídica;
- DJEN;
- normalização de publicações;
- Controladoria;
- radar de processos;
- motor determinístico de prazos;
- sincronização DJEN → Controladoria;
- automações programadas;
- geração de documentos.

### Em evolução

- Bibliotecário Jurídico;
- RAG jurídico;
- pesquisa jurisprudencial;
- expansão do motor de prazos;
- melhoria dos parsers;
- expansão dos agentes documentais;
- melhorias na interface Telegram;
- auditoria operacional.

### Futuras possibilidades

- dashboard administrativo;
- novos agentes especializados;
- integração com outras fontes processuais;
- expansão da biblioteca jurídica;
- novas automações do escritório.

## Filosofia do projeto

### Automação antes de complexidade

Automatizar o que é repetitivo sem transformar a rotina do escritório em uma operação excessivamente complexa.

### Determinismo antes de inferência

Sempre que uma tarefa crítica puder ser resolvida por regra determinística, a regra deve prevalecer sobre uma inferência de modelo de linguagem.

### IA como ferramenta

A Inteligência Artificial auxilia na interpretação, organização e interação, mas não deve ser tratada como fonte autônoma de verdade jurídica.

### Humano no circuito

Situações ambíguas ou que não possam ser resolvidas com segurança devem retornar para revisão profissional.

### Privacidade

Dados operacionais do escritório permanecem separados do código público.

### Modularidade

Os agentes devem poder evoluir sem transformar o núcleo do sistema em um componente monolítico.

## Responsabilidade profissional

O Agente Jurídico OLV é uma ferramenta de automação.

Os resultados produzidos pelo sistema devem ser conferidos pelo profissional responsável antes de serem utilizados em atividade jurídica.

O projeto não fornece aconselhamento jurídico autônomo e não substitui:

- análise profissional;
- consulta à legislação vigente;
- consulta à jurisprudência aplicável;
- conferência de publicações;
- verificação de prazos;
- revisão de documentos;
- tomada de decisões processuais.

## Direitos autorais

© 2026 Raphael Vitor Aragão de Oliveira e OLV Community Contributors.

Este repositório disponibiliza parte da infraestrutura técnica desenvolvida para o Agente Jurídico OLV.

A disponibilização pública do código não implica autorização automática para utilização de metodologias internas, estratégias profissionais, dados privados, bases proprietárias ou infraestrutura operacional associadas ao desenvolvimento original.

Elementos privados ou deliberadamente não publicados não fazem parte deste repositório.

Salvo autorização expressa dos respectivos titulares dos direitos, permanecem reservados os direitos de reprodução, distribuição, exploração comercial e demais utilizações não autorizadas.

## Origem do projeto

O OLV Community foi desenvolvido a partir do trabalho realizado por Raphael Vitor Aragão de Oliveira no projeto Agente Jurídico OLV, com o objetivo de disponibilizar uma versão pública, instalável e adaptável de suas funcionalidades exportáveis.

O projeto é mantido sob modelo comunitário, sendo incentivadas contribuições, adaptações e melhorias compatíveis com sua licença.

## Autor

**Raphael Vitor Aragão de Oliveira**

Criador e desenvolvedor original do Agente Jurídico OLV.

Projeto desenvolvido para automação e pesquisa aplicada em tecnologia jurídica.
