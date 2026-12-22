// Minimal Node.js 18+ SDK stub for Solana (SOL) Cross-Chain Swap Connector
const BASE_URL = process.env.SWAPVEIL_URL || "https://swapveil.com";

export async function getRates() {
  const res = await fetch(`${BASE_URL}/api/rates`);
  if (!res.ok) throw new Error(`Rates error: ${res.status}`);
  return res.json();
}

export async function createSwap({
  sendCoinId = "sol",
  getCoinId = "xmr",
  sendAmount = 5.0,
  destAddress,
  refundAddress,
}) {
  const res = await fetch(`${BASE_URL}/api/swaps`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ sendCoinId, getCoinId, sendAmount, destAddress, refundAddress }),
  });
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data.order;
}

export async function getSwapStatus(orderId) {
  const res = await fetch(`${BASE_URL}/api/swaps/${encodeURIComponent(orderId)}`);
  const data = await res.json();
  if (!res.ok) throw new Error(data.error || `HTTP ${res.status}`);
  return data.order;
}

if (import.meta.url === `file://${process.argv[1]}`) {
  getRates()
    .then((r) => console.log("SwapVeil live prices:", r.source, Object.keys(r.prices || {}).length, "coins"))
    .catch((err) => console.error(err.message));
}
