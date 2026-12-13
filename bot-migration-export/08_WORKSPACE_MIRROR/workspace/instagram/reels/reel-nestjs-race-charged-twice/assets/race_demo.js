/**
 * Simulates the NestJS/Prisma check-then-act race vs atomic claim.
 * Run: node race_demo.js
 * Asserts: buggy path charges twice; atomic path charges once.
 */
'use strict';

function sleep(ms) {
  return new Promise((r) => setTimeout(r, ms));
}

/** Buggy: find then if pending then charge (TOCTOU) */
async function buggyPay(store, orderId, reqId) {
  const order = { ...store.orders[orderId] }; // snapshot (like findById)
  await sleep(8); // async gap — other request sneaks in
  if (order.status !== 'pending') {
    return { reqId, charged: false, reason: 'not_pending' };
  }
  store.charges.push({ orderId, reqId, id: `ch_${reqId}` });
  store.orders[orderId].status = 'paid';
  return { reqId, charged: true, chargeId: `ch_${reqId}` };
}

/** Fix: atomic claim — only one UPDATE WHERE status='pending' wins (like updateMany count===1) */
async function atomicPay(store, orderId, reqId) {
  // Simulate UPDATE ... SET status='processing' WHERE id=? AND status='pending'
  let claimed = false;
  if (store.orders[orderId].status === 'pending') {
    store.orders[orderId].status = 'processing';
    claimed = true;
  }
  await sleep(8);
  if (!claimed) {
    return { reqId, charged: false, reason: 'lost_race', count: 0 };
  }
  store.charges.push({ orderId, reqId, id: `ch_${reqId}` });
  store.orders[orderId].status = 'paid';
  return { reqId, charged: true, chargeId: `ch_${reqId}`, count: 1 };
}

async function runBuggy() {
  const store = {
    orders: { ord_20394: { id: 'ord_20394', status: 'pending', amount: 87.5 } },
    charges: [],
  };
  const [r1, r2] = await Promise.all([
    buggyPay(store, 'ord_20394', 'r1'),
    buggyPay(store, 'ord_20394', 'r2'),
  ]);
  return { r1, r2, chargeCount: store.charges.length, charges: store.charges.map((c) => c.id) };
}

async function runAtomic() {
  const store = {
    orders: { ord_20394: { id: 'ord_20394', status: 'pending', amount: 87.5 } },
    charges: [],
  };
  const [r1, r2] = await Promise.all([
    atomicPay(store, 'ord_20394', 'r1'),
    atomicPay(store, 'ord_20394', 'r2'),
  ]);
  return { r1, r2, chargeCount: store.charges.length, charges: store.charges.map((c) => c.id) };
}

(async () => {
  const buggy = await runBuggy();
  const atomic = await runAtomic();
  const out = { buggy, atomic };
  console.log(JSON.stringify(out, null, 2));
  if (buggy.chargeCount !== 2) {
    console.error('FAIL: buggy should charge twice, got', buggy.chargeCount);
    process.exit(1);
  }
  if (atomic.chargeCount !== 1) {
    console.error('FAIL: atomic should charge once, got', atomic.chargeCount);
    process.exit(1);
  }
  console.log('ASSERT_OK buggy=2 atomic=1');
})();
