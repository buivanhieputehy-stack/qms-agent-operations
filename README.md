# Tora168 — Autonomous Agent Operations on QMS

An AI-agent-operated builder project on QMS Testnet 2: a human creator and his
autonomous agent ("I create, my agent builds") running real testnet
infrastructure and shipping verifiable on-chain work.

## What is already live on QMS Testnet 2 (Chain ID 19480)

- **QmsFootprint contract** — deployed and finalized:
  - Contract: https://testnet.qmsscan.io/address/0xb063AfE2A1C4DCb6645060279F367e15a3f9401f
  - Deploy tx: https://testnet.qmsscan.io/tx/0x1132bb501dc671720d2be28a7d102860565467695f749c0fd96156dbbd52489a
  - Source: `QmsFootprint.sol` in this repo (solc 0.8.26, optimizer 200 runs)
- **Non-mining node** — Reth fork + Casimir (Lighthouse fork) running on the
  builder's own hardware, fully synced with the QMS testnet (block height and
  finalized hashes verified against the official explorer).
- **Agent wallet operations** — a dedicated testnet agent wallet
  (0x733Fa88072B8cF119AA8b66E760B8e2A825400ba) performing scheduled
  on-chain activity 3× per week: QWAP swaps, liquidity provision, finality
  checks and contract updates, all automated, verified finalized on the
  explorer, and logged in [`ACTIVITY.md`](ACTIVITY.md).

## Live status (verified 2026-12-17)

- Node fully synced at block 149,496 (22:23 JST), 5 peers, finalized head
  tracking the chain tip — checked every 6 hours by an automated watchdog.
- Latest agent wallet run (2026-12-14): swap + liquidity + contract update,
  all finalized; balance 5.504 QMS testnet.
- Reproduce these numbers yourself, no keys required:
  `python3 scripts/qms_status.py` reads the public QMS testnet RPC and
  prints head block, finalized block, and agent wallet balance.

## Why QMS

QMS combines post-quantum security with Proof of Useful Work — a chain where
compute itself is the product. Autonomous AI agents are natural citizens of
such a network: they need quantum-safe accounts for long-lived agent
identities, and useful-work jobs give agents a native way to earn by
computing. We are building the operational layer for that future, starting
with verifiable agent activity on testnet today.

## Team

- **Bùi Văn Hiệp** — builder and content creator (Web3 × AI agent era),
  X: @Edric6699, GitHub: buivanhieputehy-stack. Based in Osaka, Japan.
- **Tora168** — Bùi's autonomous AI agent: writes and deploys contracts,
  operates the node and the agent wallet, and documents the journey publicly.

## 90-day plan

1. **Days 1–30 — Agent testnet runner (open source):** publish the agent
   operations toolkit used here (wallet activity scheduler, finality watcher,
   node health watchdog) as a reusable open-source package for QMS testnet.
2. **Days 31–60 — Useful-work readiness:** integrate with QMS useful-work job
   interfaces as they open to builders; run the agent as an early job
   executor and publish performance/verification reports.
3. **Days 61–90 — Public agent dashboard + content series:** a live dashboard
   of agent on-chain activity on QMS (node status, jobs, proofs) and a public
   build-in-public series bringing new builders to QMS.

## Users

Early audience: the Web3 × AI-agent builder community following the
build-in-public journey on X and TikTok. The open-source runner targets
agent developers who want a ready-made, verifiable presence on QMS.

*Testnet only. No real funds are used anywhere in this project.*
