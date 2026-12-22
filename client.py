"""Minimal Python 3 standard-library SDK stub for Solana (SOL) Cross-Chain Swap Connector."""
import json
import urllib.request


class SwapVeilClient:
    def __init__(self, base_url: str = "https://swapveil.com") -> None:
        self.base_url = base_url.rstrip("/")

    def get_rates(self) -> dict:
        with urllib.request.urlopen(f"{self.base_url}/api/rates", timeout=15) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def create_swap(
        self,
        dest_address: str,
        send_coin: str = "sol",
        get_coin: str = "xmr",
        send_amount: float = 5.0,
        refund_address: str = "",
    ) -> dict:
        payload = json.dumps(
            {
                "sendCoinId": send_coin,
                "getCoinId": get_coin,
                "sendAmount": send_amount,
                "destAddress": dest_address,
                "refundAddress": refund_address,
            }
        ).encode("utf-8")
        req = urllib.request.Request(
            f"{self.base_url}/api/swaps",
            data=payload,
            headers={"Content-Type": "application/json"},
            method="POST",
        )
        with urllib.request.urlopen(req, timeout=20) as resp:
            return json.loads(resp.read().decode("utf-8"))

    def get_swap_status(self, order_id: str) -> dict:
        with urllib.request.urlopen(
            f"{self.base_url}/api/swaps/{order_id}", timeout=15
        ) as resp:
            return json.loads(resp.read().decode("utf-8"))


if __name__ == "__main__":
    c = SwapVeilClient()
    rates = c.get_rates()
    print("SwapVeil rates source:", rates.get("source"), "| coins:", len(rates.get("prices", {})))
