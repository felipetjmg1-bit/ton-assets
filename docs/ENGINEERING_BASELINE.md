# Baseline de engenharia: TON Assets

> Documento de referência para manutenção. Status e capacidades abaixo descrevem apenas o escopo documentado no repositório; não representam certificação, validação independente ou prontidão de produção.

## Identificação e maturidade

- **Projeto:** TON Assets
- **Maturidade observada:** Fork e catálogo de dados
- **Organização responsável:** Impulso Digital Soluções em IA
- **Repositório:** https://github.com/felipetjmg1-bit/ton-assets

## Escopo verificável

Fork do tonkeeper/ton-assets com fontes YAML de ativos e geração de artefatos JSON/README. Respeitar autoria, upstream e licença original.

## Arquitetura observável

YAML e scripts Python; catálogo de jettons, contas e coleções TON.

## Instalação e execução

Siga os comandos e pré-requisitos da seção correspondente no [README](../README.md). Não execute comandos presumidos: quando não houver instrução de instalação, registre essa lacuna antes de declarar o projeto reproduzível.

## Plano mínimo de validação

Comparar com upstream; validar schema YAML/JSON, endereços e saída do gerador; executar testes disponíveis; documentar origem de cada dado.

## Segurança, privacidade e limites

Preservar créditos e licença upstream; não alterar endereços sem fonte; tratar metadados externos como não confiáveis.

## Critérios para declarar uma versão pronta

- [ ] Instalação reproduzível a partir de ambiente limpo.
- [ ] Testes automatizados executados e resultado registrado.
- [ ] Configuração e variáveis de ambiente documentadas, sem segredos versionados.
- [ ] Limitações, dependências externas e dados demonstrativos identificados.
- [ ] Release com changelog, versão e instruções de rollback.
- [ ] Evidências de execução anexadas sem expor dados pessoais ou credenciais.

## Política de atualização

Atualize este documento sempre que arquitetura, dependências, capacidades, limites ou maturidade mudarem. Diferencie claramente **planejado**, **implementado**, **testado** e **validado externamente**.
