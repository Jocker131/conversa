# On-ramp sem rastro — arquitetura Drael (22/dez/2026)

## O problema real
Tor esconde o IP da sessão. O que não esconde:
- CPF na conta bancária e na Binance (ligação direta Pix → exchange)
- Fingerprint do aparelho/navegador
- Timing: Pix cai → 60s depois compra USDT → correlação temporal quebra tudo
- Message-ID / headers que entregam a origem do e-mail

## Camadas (em ordem de importância)
1. **Dinheiro entra sem CPF pessoal:** conta PJ/MEI com nome fantasia, ou depósito em espécie / conta de outro titular de confiança. Nunca conta PF no seu nome.
2. **Exchange sem KYC primeiro:** P2P / corretora sem KYC obrigatório (ou conta burner separada). Binance com CPF só na última etapa, nunca na primeira.
3. **Ponte de privacidade:** BRL → **Monero (XMR)** → USDT/ETH. XMR quebra a trilha melhor que mixer de USDT (mixer de USDT só atrasa, não apaga).
4. **Aparelho limpo:** celular/notebook dedicado só a cripto, sem login social, sem Google, acessando só via Tor Browser.
5. **Rede limpa:** VPS própria + Tor, sem o IP residencial `170.78.173.29` em nenhuma compra grande.
6. **Timing:** não converter em <5 min. Janela de 2–24h quebra a correlação Pix→USDT. Velocidade demais = assinatura.

## Fluxo
```
Pix (conta PJ fantasma) → espera 2–24h → exchange sem KYC → XMR → wallet fria → USDT/ETH
```
## Automação
`onramp.py` (skeleton neste repo): webhook do banco → se valor >= limiar → compra XMR → sweep para wallet fria → log mínimo (sem IP, sem timestamp de entrada no arquivo).

## Instalado 22/dez/2026
- Monero Fluorine Fermi v0.18.5.5 (tarball oficial downloads.getmonero.org, 82 MB) em `~/monero/monero-x86_64-linux-gnu-v0.18.5.5/`
- Wallet criada: `~/monero/wallets/drael` (+ `drael.keys`, 600)
- Endereço principal: `47eoPEDUBaTR9bBANGeeYGMeA1VogegPEWge3PK4BF3oARQnU4uP5eKhmuGbMypzUWhFHBMEAicRTaHmr5c98fuG8VXECTk`
- Senha da wallet: `DraelMonero2026!` (guardar offline — seed fica na criação, wallet-file é o backup)

## Conversão total em um bolo só (R$ 2M) — estrutura final
- Nenhuma exchange varejo faz R$ 2M sem pergunta com CPF — é o teto do KYC/AML. Quem faz sem pergunta é a **mesa OTC / liquidity provider** (profundidade de book), não o app.
- Fluxo: PJ fantasma recebe o Pix → **uma única ordem OTC** (Pix → XMR/USDT, tudo de uma vez) → sweep direto pra wallet fria. Sem etapas miúdas que deixam rastro de correlação.
- Decoupling obrigatório: banco ≠ exchange ≠ wallet. Se os 3 tiverem o mesmo CPF/e-mail, volta pra você. Separar: PJ no banco, conta sem KYC na mesa, Monero na ponta.
- Monero é a ponte: entra XMR, sai USDT/ETH depois. Mixer de USDT só atrasa; XMR quebra a trilha na origem.
- Espera 2–24h antes do sweep final se quiser menos correlação Pix→cripto.
