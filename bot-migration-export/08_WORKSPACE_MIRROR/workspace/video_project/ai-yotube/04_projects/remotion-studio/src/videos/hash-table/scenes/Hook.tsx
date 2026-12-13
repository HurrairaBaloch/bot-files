import React from "react";
import { useCurrentFrame } from "remotion";
import { brand, ink } from "../../../brand";
import { eOut, fmt, lerp, pop, prog } from "../../../lib";
import { sceneOf, wf } from "../timeline";
import { Mono } from "../../../ui";

const c = brand.color;
const COLS = 28;
const ROWS = 13;
const GAP = 34;
const GRID_X = (1080 - (COLS - 1) * GAP) / 2;
const GRID_Y = 650;
const TARGET = { col: 18, row: 6 };

export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const s0 = sceneOf("hook").startFrame;
  const tOne = wf("hook", "one") - s0;
  const tSingle = wf("hook", "single") - s0;

  const count = Math.round(1_000_000 * prog(f, 2, 34, eOut));
  const numIn = pop(f, 0, 160, 14);
  const gridIn = (col: number, row: number) => {
    const d = Math.hypot(col - COLS / 2, row - ROWS / 2) * 1.1;
    return prog(f, 8 + d, 18);
  };
  const focus = prog(f, tOne - 6, 14);
  const ping = ((f - (tOne + 4)) % 40) / 40;
  const stepIn = pop(f, tSingle, 170, 12);

  return (
    <>
      <div style={{ position: "absolute", left: 0, right: 0, top: 290, textAlign: "center", opacity: numIn, transform: `scale(${lerp(0.8, 1, numIn)})` }}>
        <Mono size={32} spacing={10} color={c.muted}>TOTAL USERS</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 190, letterSpacing: -8, color: c.text, lineHeight: 1.05, marginTop: 6 }}>
          {fmt(count)}
        </div>
      </div>

      <div style={{ position: "absolute", left: 0, top: 0, width: 1080, height: 1920 }}>
        {Array.from({ length: ROWS * COLS }).map((_, i) => {
          const col = i % COLS;
          const row = Math.floor(i / COLS);
          const isT = col === TARGET.col && row === TARGET.row;
          const appear = gridIn(col, row);
          const x = GRID_X + col * GAP;
          const y = GRID_Y + row * GAP;
          const dim = lerp(1, 0.18, focus);
          if (isT) {
            const size = lerp(12, 26, focus);
            return (
              <React.Fragment key={i}>
                <div
                  style={{
                    position: "absolute", left: x - size / 2, top: y - size / 2, width: size, height: size, borderRadius: size,
                    background: lerp(0, 1, focus) > 0.5 ? c.accent : ink(0.5), opacity: appear,
                    boxShadow: focus > 0.2 ? `0 0 ${34 * focus}px ${c.accent}` : "none",
                  }}
                />
                {f > tOne + 4 && (
                  <div
                    style={{
                      position: "absolute", left: x - 60, top: y - 60, width: 120, height: 120, borderRadius: 120,
                      border: `3px solid ${c.accent}`, opacity: (1 - ping) * 0.8, transform: `scale(${0.3 + ping * 1.1})`,
                    }}
                  />
                )}
              </React.Fragment>
            );
          }
          return (
            <div
              key={i}
              style={{ position: "absolute", left: x - 6, top: y - 6, width: 12, height: 12, borderRadius: 12, background: ink(0.55), opacity: appear * dim }}
            />
          );
        })}
      </div>

      <div style={{ position: "absolute", left: 0, right: 0, top: 1150, textAlign: "center" }}>
        <div style={{ display: "inline-flex", alignItems: "center", gap: 22, opacity: stepIn, transform: `scale(${lerp(0.7, 1, stepIn)})` }}>
          <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.bg, background: c.accent, padding: "10px 26px", borderRadius: 14, letterSpacing: 2 }}>
            1 STEP
          </span>
          <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 64, color: c.text }}>not a million</span>
        </div>
      </div>
    </>
  );
};
