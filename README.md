# Agente Jurídico OLV Community

Ferramentas para advogados e desenvolvedores que precisam organizar audiências, preparar documentos e tratar publicações judiciais com revisão humana. Esta candidata preserva a instalação e a configuração próprias da edição Community e usa processamento local como padrão.

**Candidata de desenvolvimento.** A configuração e os testes direcionados podem ser exercitados em ambiente descartável. O Dashboard é opcional e inicia desabilitado. Audiências tem demonstração sintética. Fluxos de geração jurídica exigem modelos genéricos aprovados, fornecidos separadamente. A [matriz de capacidades](docs/capacidades.md) indica quais recursos estão integrados e quais são experimentais.

## Começar no Linux

```bash
bash install.sh --check
bash install.sh
./olv setup
./olv doctor
```

O primeiro comando é uma pré-verificação local. A instalação integral baixa dependências. Consulte o [guia de instalação e configuração](docs/instalacao.md) para o Dashboard opcional, os perfis de execução e os dados locais.

Telegram, consultas DJEN e provedores opcionais envolvem rede quando usados. Em fluxos jurídicos, revise os dados e o documento antes de enviar, registrar uma audiência, publicar uma peça ou tomar uma decisão sobre prazos.

- [Módulos](docs/modulos/README.md) e [matriz de capacidades](docs/capacidades.md)
- [Histórico](CHANGELOG.md), [planejamento](ROADMAP.md), [segurança](SECURITY.md) e [contribuição](CONTRIBUTING.md)
- [OLV-GIT-01](docs/protocolos/OLV-GIT-01.md) e [OLV-SEC-01](docs/protocolos/OLV-SEC-01.md)

Licença da edição comunitária em [LICENSE](LICENSE). Materiais complementares e componentes propostos para incorporação exigem verificação própria de direitos.
