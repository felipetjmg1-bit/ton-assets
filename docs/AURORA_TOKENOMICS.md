# AURORA I.D — parâmetros econômicos declarados

## Identidade registrada do Jetton Master

| Campo | Valor |
|---|---|
| Rede pretendida | TON |
| Nome | AURORA I.D |
| Símbolo | AUR I.D |
| Jetton Master (endereço raw registrado) | `0:e5bac0f8f3e2311a85832c1b0b144b355da314aaa2065ba8521eb6dd8033c3af` |
| Arquivo de origem no catálogo | `jettons/Aurora.yaml` |
| Decimais declarados | 9 |

O endereço acima é o registro canônico atualmente presente na branch principal do repositório, também refletido em `jettons.json`. O histórico da PR #1 registra a correção do endereço e dos metadados. Uma branch histórica chamada `add-aurid` contém outro endereço e outro nome/símbolo; ela não deve ser usada como identidade da AURORA I.D.

**Limite da evidência:** o registro GitHub prova o que o catálogo declara, não prova por si só que o contrato está ativo na TON Mainnet ou que seu estado on-chain corresponde ao catálogo. A consulta independente aos exploradores/API da rede não foi concluída nesta auditoria.

## Parâmetros econômicos definidos pelo responsável pelo projeto

| Parâmetro | Definição |
|---|---|
| Supply máximo pretendido | 100.000.000 AUR I.D |
| Precisão | 9 casas decimais |

Esses parâmetros registram a intenção econômica do projeto. O arquivo `jettons/Aurora.yaml` contém metadados de catálogo e endereço informado. Ele **não implementa nem prova** limite de emissão, supply já emitido, distribuição, bloqueio de mint ou saldo.

## Unidade mínima

Com 9 casas decimais, uma unidade inteira corresponde a 1.000.000.000 unidades-base. O supply máximo nominal corresponderia a 100.000.000.000.000.000 unidades-base, se e somente se o contrato tiver sido implementado com esses parâmetros e validado.

## Evidências exigidas antes de qualquer comercialização

1. Endereço Master confirmado por duas fontes independentes na TON Mainnet e estado consultado.
2. Supply total on-chain e saldo de cada carteira de tesouraria reconciliados.
3. Código-fonte do contrato identificado pelo mesmo hash/código do contrato implantado.
4. Prova técnica de que mint adicional é impossível após a emissão autorizada, ou descrição transparente de qualquer autoridade remanescente.
5. Testes de integração em testnet e revisão independente de segurança.
6. Plano de distribuição, vesting, alocações, tesouraria e conflitos de interesse publicado.
7. Parecer jurídico/tributário adequado ao modelo de oferta e à jurisdição.

## Política de comunicação

Não anunciar preço garantido, valorização, rendimento, recompra, liquidez ou listagem sem evidência e autorização operacional correspondentes. Não apresentar supply máximo declarado como supply circulante ou como prova de escassez on-chain.

Este documento não é oferta pública, recomendação de investimento nem promessa de retorno.
