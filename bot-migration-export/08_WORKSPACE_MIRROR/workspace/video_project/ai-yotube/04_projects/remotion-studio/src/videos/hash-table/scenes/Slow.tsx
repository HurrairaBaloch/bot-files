import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { clamp, eIn, fmt, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { card, Mono, SceneTitle } from "../../../ui";

const c = brand.color;
const COLS = 6;
const ROWS = 5;
const CW = 140;
const CH = 108;
const GAP = 12;
const GX = (1080 - (COLS * CW + (COLS - 1) * GAP)) / 2;
const GY = 450;

export const Slow: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("slow").startFrame;
  const tCheck = wf("slow", "check") - s0;
  const tMillion = wf("slow", "million") - s0;
  const tLinear = wf("slow", "linear") - s0;

  const scanP = clamp((f - tCheck) / (tLinear - tCheck + 20));
  const count = Math.round(1_000_000 * eIn(clamp((f - tCheck) / (tMillion + 40 - tCheck))));
  const cells = COLS * ROWS;
  const loops = 7;
  const head = f < tCheck ? -1 : Math.floor(eIn(scanP) * cells * loops);
  const cur = head < 0 ? -1 : head % cells;
  const lap = Math.floor(head / cells);
  const badge = pop(f, tLinear, 170, 11);
  const slam = f >= tLinear ? Math.max(0, 1 - (f - tLinear) / 10) : 0;

  return (
    <>
      <SceneTitle kicker="01 / THE PROBLEM" title="The slow" accent="way" />

      <div style={{ position: "absolute", left: 0, top: 0 }}>
        {Array.from({ length: cells }).map((_, i) => {
          const col = i % COLS;
          const row = Math.floor(i / COLS);
          const appear = prog(f, 6 + (col + row) * 1.6, 12);
          const visited = head >= 0 && (lap > 0 || i < cur);
          const isCur = i === cur;
          const dimAll = f >= tLinear ? 0.45 : 1;
          return (
            <div
              key={i}
              style={{
                position: "absolute", left: GX + col * (CW + GAP), top: GY + row * (CH + GAP), width: CW, height: CH,
                ...card(isCur ? 1 : 0, c.amber), opacity: appear * dimAll, transform: `scale(${lerp(0.7, 1, appear)})`,
                background: isCur ? alpha(c.amber, 0.22) : visited ? ink(0.03) : undefined,
                display: "flex", alignItems: "center", justifyContent: "center",
              }}
            >
              <Mono size={30} color={isCur ? c.amber : visited ? ink(0.18) : c.muted} weight={700}>
                {isCur ? "?" : visited ? "x" : "·"}
              </Mono>
            </div>
          );
        })}
      </div>

      <div style={{ position: "absolute", left: 60, right: 60, top: 1105, display: "flex", justifyContent: "space-between", alignItems: "flex-end", opacity: prog(f, tCheck - 4, 12) }}>
        <div>
          <Mono size={28} spacing={6}>CHECKS</Mono>
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 86, color: f >= tLinear ? c.red : c.amber, letterSpacing: -3, lineHeight: 1 }}>{fmt(count)}</div>
        </div>
        <div
          style={{
            opacity: badge, transform: `scale(${lerp(0.6, 1, badge) + slam * 0.12})`, transformOrigin: "100% 100%",
            border: `2px solid ${c.red}`, background: alpha(c.red, 0.14), borderRadius: 20, padding: "14px 26px", textAlign: "right",
            boxShadow: `0 0 ${40 * (0.4 + slam)}px ${alpha(c.red, 0.4)}`,
          }}
        >
          <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 54, color: c.red }}>O(n)</div>
          <Mono size={22} color={c.red} spacing={4}>LINEAR TIME</Mono>
        </div>
      </div>
    </>
  );
};
