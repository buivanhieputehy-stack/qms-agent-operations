#!/usr/bin/env python3
"""Print live QMS Testnet 2 status from the public RPC. No keys required.

Reads the official public endpoint (https://rpc.testnet.qms.finance,
Chain ID 19480) and reports the head block, the finalized block, and the
project agent wallet balance. Python 3 standard library only.

Usage: python3 scripts/qms_status.py
"""

import json
import urllib.error
import urllib.request

RPC_URL = "https://rpc.testnet.qms.finance"
AGENT_WALLET = "0x733Fa88072B8cF119AA8b66E760B8e2A825400ba"
CONTRACT = "0xb063AfE2A1C4DCb6645060279F367e15a3f9401f"


def rpc(method, params):
    payload = json.dumps(
        {"jsonrpc": "2.0", "id": 1, "method": method, "params": params}
    ).encode()
    request = urllib.request.Request(
        RPC_URL,
        data=payload,
        headers={
            "Content-Type": "application/json",
            "User-Agent": "qms-status/1.0 (+https://github.com/buivanhieputehy-stack/qms-agent-operations)",
            "Accept-Encoding": "identity",
            "Connection": "close",
        },
    )
    last_error = None
    for _ in range(3):
        try:
            with urllib.request.urlopen(request, timeout=20) as response:
                result = json.load(response)
            break
        except urllib.error.HTTPError as error:
            if error.code in (307, 308) and error.headers.get("Location"):
                # urllib does not re-POST on redirect; follow it manually.
                request = urllib.request.Request(
                    error.headers["Location"],
                    data=payload,
                    headers=request.headers,
                )
                last_error = error
                continue
            last_error = error
        except Exception as error:  # transient network/proxy hiccup: retry
            last_error = error
    else:
        raise RuntimeError(f"{method} failed after retries: {last_error}")
    if "error" in result:
        raise RuntimeError(f"{method} failed: {result['error']}")
    return result["result"]


def main():
    chain_id = int(rpc("eth_chainId", []), 16)
    head = int(rpc("eth_blockNumber", []), 16)
    finalized_block = rpc("eth_getBlockByNumber", ["finalized", False])
    finalized = int(finalized_block["number"], 16)
    balance_wei = int(rpc("eth_getBalance", [AGENT_WALLET, "latest"]), 16)

    print(f"QMS Testnet 2 (Chain ID {chain_id})")
    print(f"  Head block:       {head:,}")
    print(f"  Finalized block:  {finalized:,}  (lag {head - finalized} blocks)")
    print(f"  Agent wallet:     {AGENT_WALLET}")
    print(f"  Wallet balance:   {balance_wei / 1e18:.6f} QMS (testnet)")
    print(f"  Footprint contract: {CONTRACT}")


if __name__ == "__main__":
    main()
