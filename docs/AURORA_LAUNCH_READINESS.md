# AURORA I.D — checklist de prontidão para lançamento

Este checklist separa catálogo, implantação, operação comercial e conformidade. Marcar um item exige evidência verificável; intenção ou documentação isolada não equivale a conclusão.

## A. Identidade e catálogo

- [x] Nome, símbolo e precisão declarados no YAML.
- [x] Endereço Master registrado no catálogo.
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

**Não pronto para venda ou lançamento comercial.** O repositório examinado é um fork de catálogo de ativos TON. A presença de um endereço em YAML não comprova que o contrato foi implantado, que o supply está limitado ou que a carteira/tesouraria está sob controle da empresa.

Nenhum item pendente deve ser marcado como concluído sem evidência verificável.
