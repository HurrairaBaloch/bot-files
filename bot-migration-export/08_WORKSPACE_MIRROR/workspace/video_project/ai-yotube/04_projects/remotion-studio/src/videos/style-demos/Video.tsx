/**
 * Short silent demos of the optional 2026-11-14 presentation templates.
 * Not a publishable ByteCode Reel — no voice, no captions, not in the main videos registry.
 */
import React from "react";
import { AbsoluteFill, Sequence } from "remotion";
import { applyTheme, brand } from "../../brand";
import { FontsGate } from "../../fonts";
import { FPS } from "../../lib";
import { Background, Mono } from "../../ui";
import {
  AccentFlash,
  DropGraph,
  DualActorRace,
  FilmStrip,
  FilterGate,
  FloodOverload,
  InterviewHook,
  InterviewSayThis,
  LayerStack,
  LevelMetric,
  LoadBalancerBoard,
  StampSlam,
  StatTiles,
  TitleSlam,
  TradeoffSlider,
  WindowEncode,
  WrongRightSplit,
} from "../../shared/styles";

export const SEG = 3 * FPS;
export const SHOTS = 8;
export const STYLE_DEMOS_DURATION = SEG * SHOTS;
export const SHOTS15 = 5;
export const STYLE_DEMOS15_DURATION = SEG * SHOTS15;
export const SHOTS15B = 4;
export const STYLE_DEMOS15B_DURATION = SEG * SHOTS15B;

const Label: React.FC<{ n: string; name: string }> = ({ n, name }) => {
  const col = brand.color;
  return (
    <div style={{ position: "absolute", left: 60, right: 60, top: 248, display: "flex", justifyContent: "space-between", alignItems: "baseline" }}>
      <Mono size={22} color={col.accent} weight={700} spacing={3}>{n}  {name}</Mono>
      <Mono size={20} color={col.muted} weight={700} spacing={2}>{brand.handle}</Mono>
    </div>
  );
};

const Shot: React.FC<{ theme: string; n: string; name: string; children: React.ReactNode }> = ({ theme, n, name, children }) => {
  applyTheme(theme);
  return (
    <AbsoluteFill style={{ backgroundColor: brand.color.bg }}>
      <Background />
      <Label n={n} name={name} />
      {children}
    </AbsoluteFill>
  );
};

export const StyleDemos: React.FC = () => (
  <FontsGate>
    <AbsoluteFill style={{ backgroundColor: "#060A0D" }}>
      <Sequence from={0 * SEG} durationInFrames={SEG}>
        <Shot theme="mint" n="01" name="InterviewHook">
          <InterviewHook question="How do you stop two users buying the" accent="last item?" />
        </Shot>
      </Sequence>
      <Sequence from={1 * SEG} durationInFrames={SEG}>
        <Shot theme="orange" n="02" name="TitleSlam">
          <TitleSlam line1="DIRTY" line2="READ" sub="CLASSIC INTERVIEW PROBLEM" tone="bad" />
        </Shot>
      </Sequence>
      <Sequence from={2 * SEG} durationInFrames={SEG}>
        <Shot theme="mint" n="03" name="DualActorRace">
          <DualActorRace
            left={{ name: "USER A", item: "Last seat", detail: "1 left", cta: "Book now" }}
            right={{ name: "USER B", item: "Last seat", detail: "1 left", cta: "Book now" }}
            resourceLabel="SEATS"
            resourceValue="seats: 1"
            conflictLabel="1 seat  ·  2 bookings"
          />
        </Shot>
      </Sequence>
      <Sequence from={3 * SEG} durationInFrames={SEG}>
        <Shot theme="cyan" n="04" name="WrongRightSplit">
          <WrongRightSplit
            wrong={{
              tag: "JUNIOR ANSWER",
              title: "Check, then write",
              lines: [
                { text: "if stock > 0:", color: "red" },
                { text: "    stock -= 1", color: "muted" },
              ],
            }}
            right={{
              tag: "SENIOR ANSWER",
              title: "One atomic query",
              lines: [
                { text: "UPDATE seats SET n = n-1", color: "accent" },
                { text: "WHERE id=? AND n > 0;", color: "text" },
              ],
            }}
          />
        </Shot>
      </Sequence>
      <Sequence from={4 * SEG} durationInFrames={SEG}>
        <Shot theme="lime" n="05" name="LevelMetric">
          <LevelMetric
            level={7}
            total={7}
            name="Error budgets"
            metricLabel="TARGET UPTIME"
            metricValue="99.9%"
            budgetLabel="ERROR BUDGET"
            budgetText="0:00 left"
          />
        </Shot>
      </Sequence>
      <Sequence from={5 * SEG} durationInFrames={SEG}>
        <Shot theme="purple" n="06" name="TradeoffSlider">
          <TradeoffSlider
            title="Where is the threshold?"
            leftLabel="FALSE ACCEPT"
            rightLabel="FALSE REJECT"
            lowCaption="Someone else gets in"
            highCaption="You get locked out"
          />
        </Shot>
      </Sequence>
      <Sequence from={6 * SEG} durationInFrames={SEG}>
        <Shot theme="orange" n="07" name="StatTiles">
          <StatTiles
            headline="One hash function."
            tiles={[
              { value: "O(1)", label: "LOOKUP" },
              { value: "O(n)", label: "WORST CHAIN" },
              { value: "0.7", label: "LOAD FACTOR" },
            ]}
            badgeKicker="STAYS"
            badge="FAST"
          />
        </Shot>
      </Sequence>
      <Sequence from={7 * SEG} durationInFrames={SEG}>
        <Shot theme="mint" n="08" name="InterviewSayThis">
          <InterviewSayThis
            items={[
              { title: "Check + update", sub: "One atomic query, WHERE n > 0", at: 12 },
              { title: "Spike traffic?", sub: "Put the overflow on a queue", at: 36 },
            ]}
          />
        </Shot>
      </Sequence>
    </AbsoluteFill>
  </FontsGate>
);


const osiLayers = [
  { n: "7", name: "Application" },
  { n: "6", name: "Presentation" },
  { n: "5", name: "Session" },
  { n: "4", name: "Transport" },
  { n: "3", name: "Network" },
  { n: "2", name: "Data link" },
  { n: "1", name: "Physical" },
];

/** New optional templates from the 2026-11-15 reference Reels. Silent, not a publishable ByteCode Reel. */
export const StyleDemos15: React.FC = () => (
  <FontsGate>
    <AbsoluteFill style={{ backgroundColor: "#060A0D" }}>
      <Sequence from={0 * SEG} durationInFrames={SEG}>
        <Shot theme="cyan" n="09" name="LayerStack">
          <LayerStack layers={osiLayers} payload="PHOTO" />
        </Shot>
      </Sequence>
      <Sequence from={1 * SEG} durationInFrames={SEG}>
        <Shot theme="mint" n="10" name="LoadBalancerBoard">
          <LoadBalancerBoard
            algo="LEAST CONNECTIONS"
            servers={[
              { id: "A", conns: 3, health: "up" },
              { id: "B", conns: 1, health: "up" },
              { id: "C", conns: 2, health: "slow" },
              { id: "D", conns: 0, health: "down" },
            ]}
          />
        </Shot>
      </Sequence>
      <Sequence from={2 * SEG} durationInFrames={SEG}>
        <Shot theme="orange" n="11" name="FloodOverload">
          <FloodOverload title="WHAT IS A DDoS?" capacityLabel="CAPACITY" capacityValue="2,000 req/s" clients={14} />
        </Shot>
      </Sequence>
      <Sequence from={3 * SEG} durationInFrames={SEG}>
        <Shot theme="cyan" n="12" name="FilterGate">
          <FilterGate
            source="Beijing phone"
            gate="INSPECTION"
            targets={[
              { label: "Instagram", ok: false },
              { label: "Maps", ok: true },
              { label: "Mail", ok: true },
            ]}
            bypass="homegrown apps"
          />
        </Shot>
      </Sequence>
      <Sequence from={4 * SEG} durationInFrames={SEG}>
        <Shot theme="paper" n="13" name="WindowEncode">
          <WindowEncode
            tokens={["A","B","C","A","B","C","A","B","C","A","B","C"]}
            source={{ start: 0, len: 3 }}
            repeat={{ start: 6, len: 3 }}
            pointer="ABC + (3, 9)"
            sizeFrom="1 GB"
            sizeTo="400 MB"
          />
        </Shot>
      </Sequence>
    </AbsoluteFill>
  </FontsGate>
);


/** New optional templates from the 2026-11-15b @doagenticly reference. Silent, not a publishable ByteCode Reel. */
export const StyleDemos15b: React.FC = () => (
  <FontsGate>
    <AbsoluteFill style={{ backgroundColor: "#060A0D" }}>
      <Sequence from={0 * SEG} durationInFrames={SEG}>
        <Shot theme="lime" n="14" name="DropGraph">
          <DropGraph startValue="100%" endValue="12%" caption="STILL WATCHING" riders={7} />
        </Shot>
      </Sequence>
      <Sequence from={1 * SEG} durationInFrames={SEG}>
        <Shot theme="lime" n="15" name="DropGraph + StampSlam">
          <DropGraph mode="flat" startValue="94%" caption="STILL WATCHING" finishLine ghostDrop riders={7} />
          <StampSlam text="FLAT  ✓" at={20} top={980} rotate={-8} />
        </Shot>
      </Sequence>
      <Sequence from={2 * SEG} durationInFrames={SEG}>
        <Shot theme="lime" n="16" name="AccentFlash">
          <AccentFlash kicker="THE MISTAKE" line="You answered too soon." stamp="TOO EARLY" />
        </Shot>
      </Sequence>
      <Sequence from={3 * SEG} durationInFrames={SEG}>
        <Shot theme="lime" n="17" name="FilmStrip">
          <div
            style={{
              position: "absolute", left: 60, right: 60, top: 520, textAlign: "center",
              fontFamily: "Inter, sans-serif", fontWeight: 800, fontSize: 64, color: "#F3F7F5", letterSpacing: -2,
            }}
          >
            End on the payoff.
          </div>
          <FilmStrip steps={["HOOK", "DELAY", "REHOOK", "PAYOFF"]} />
        </Shot>
      </Sequence>
    </AbsoluteFill>
  </FontsGate>
);
