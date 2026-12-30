# Registro de auditoria — endereço Master AURORA I.D

Data da verificação do repositório: 2026-12-30.

## Resultado

Endereço raw TON registrado como Jetton Master da AURORA I.D:

`0:e5bac0f8f3e2311a85832c1b0b144b355da314aaa2065ba8521eb6dd8033c3af`

Metadados associados:
- Nome: AURORA I.D
- Símbolo: AUR I.D
- Decimais: 9

## Evidências do repositório

1. `jettons/Aurora.yaml` na branch `main` contém o endereço e os metadados acima.
2. `jettons.json` na branch `main` contém uma entrada correspondente com o mesmo endereço, nome, símbolo e decimais.
3. O histórico contém a PR #1 intitulada “Corrige endereço master e metadados do Jetton Aurora I.D”, mesclada no commit `f898e9deb8982a8e9634f76589ecff5d9b1544d0`.
4. A branch antiga `add-aurid` contém um registro distinto (nome `Aurora`, símbolo `AUR` e outro endereço). Não deve ser confundida com o registro corrigido da AURORA I.D.

## Limite importante

Esta auditoria confirma o endereço canônico registrado no repositório e no histórico Git. Não confirma, por consulta independente à blockchain, que o endereço esteja ativo na TON Mainnet, nem revela supply, mintability, admin address, carteiras ou transações. A consulta aos exploradores/API não foi acessível nesta execução.

Para fechar a auditoria on-chain, consultar `get_jetton_data()` no endereço Master e conferir `total_supply`, `mintable`, `admin_address`, conteúdo TEP-64 e código da wallet; comparar o resultado com o contrato-fonte e com as carteiras de tesouraria.
