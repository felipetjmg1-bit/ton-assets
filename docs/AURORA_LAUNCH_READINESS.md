# AURORA I.D — checklist de prontidão para lançamento

Este checklist separa catálogo, implantação, operação comercial e conformidade. Marcar um item exige evidência verificável; intenção ou documentação isolada não equivale a conclusão.

## A. Identidade e catálogo

- [x] Nome, símbolo e precisão declarados no YAML.
- [x] Endereço Master registrado no catálogo: `0:e5bac0f8f3e2311a85832c1b0b144b355da314aaa2065ba8521eb6dd8033c3af`.
- [x] Mesmo endereço e metadados localizados em `jettons/Aurora.yaml` e na entrada correspondente de `jettons.json` na branch principal.
- [ ] Endereço conferido por duas fontes independentes na TON Mainnet.
- [ ] Metadados TEP-64 completos, hospedados em local estável e revisados.
- [ ] Identidade visual e canais oficiais sob controle da empresa.

## B. Contrato e supply

- [ ] Código-fonte do Jetton Master e Wallet disponível, versionado e reproduzível.
- [ ] Hash/código implantado comparado ao código-fonte.
- [ ] Supply on-chain reconciliado com a emissão inicial e a distribuição.
- [ ] Limite de 100.000.000 tokens e 9 casas decimais demonstrado por código e testes.
- [ ] Autoridade de mint documentada e removida/desabilitada se essa for a política aprovada.
- [ ] Testes de transfer, mint, burn, bounce, mensagens inválidas e permissões.
- [ ] Auditoria independente e plano de resposta a incidentes.

## C. Produto e receita

- [ ] Utilidade real descrita em termos de bens/serviços efetivamente entregues.
- [ ] Modelo de receita da empresa separado de valorização ou revenda do token.
- [ ] Checkout, carteira e conciliação testados em testnet.
- [ ] Política de reembolso, suporte, privacidade e termos de uso.
- [ ] Contabilidade e reconciliação de pagamentos/token.
- [ ] Liquidez, se houver, financiada e divulgada sem promessas de retorno.

## D. Jurídico e governança

- [ ] Análise jurídica brasileira do modelo de distribuição/oferta.
- [ ] Análise tributária e contábil.
- [ ] Identificação de responsáveis, riscos, conflitos e concentração de tokens.
- [ ] Divulgação pública de riscos e ausência de garantia de retorno.
- [ ] Revisão de sanções, prevenção a fraude e obrigações aplicáveis ao modelo operacional.

## E. Release

- [ ] Testes automatizados verdes em branch de release.
- [ ] Backup de dados e plano de rollback.
- [ ] Aprovação humana explícita de qualquer transação Mainnet.
- [ ] Revisão final do conteúdo público e das alegações comerciais.

## Estado atual

**Não pronto para venda ou lançamento comercial.** O endereço Master foi identificado no histórico e nos arquivos de catálogo do repositório, mas a existência/atividade e o estado do contrato ainda precisam de confirmação independente na TON Mainnet. A presença de um endereço em YAML/JSON não comprova supply limitado, autoridade de mint ou controle da carteira/tesouraria.

Nenhum item pendente deve ser marcado como concluído sem evidência verificável.
