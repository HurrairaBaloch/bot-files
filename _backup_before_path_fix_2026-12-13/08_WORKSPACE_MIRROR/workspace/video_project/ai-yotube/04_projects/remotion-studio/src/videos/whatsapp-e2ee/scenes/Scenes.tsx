import React from "react";
import { useCurrentFrame } from "remotion";
import { alpha, brand, ink } from "../../../brand";
import { lerp, pop, prog } from "../../../lib";
import { card, Mono } from "../../../ui";
import { Badge, CtaScene, Headline, RecapRows } from "../../../shared/Kit";
import { StampSlam } from "../../../shared/styles";
import { useAt } from "../timeline";

const c = brand.color;

/* ------------------------------------------------------------------ helpers */
const rnd = (seed: number) => {
  let s = (seed * 2654435761) >>> 0;
  s = (s * 1103515245 + 12345) >>> 0;
  return ((s >>> 8) & 0xffff) / 0xffff;
};
const GLYPHS = "ABCDEFGHJKLMNPQRSTUVWXYZabcdefghijkmnopqrstuvwxyz0123456789+/#$%&";
/** deterministic ciphertext that re-scrambles every `every` frames */
const cipher = (len: number, f: number, salt = 0, every = 4) => {
  const t = Math.floor(f / every);
  return Array.from({ length: len }, (_, i) => GLYPHS[Math.floor(rnd(i * 31 + t * 7 + salt * 977) * GLYPHS.length)]).join("");
};

const LockIcon: React.FC<{ size: number; col: string; open?: number; stroke?: number }> = ({ size, col, open = 0, stroke = 2 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={stroke} strokeLinecap="round" strokeLinejoin="round">
    <rect x="4" y="11" width="16" height="10" rx="2.5" />
    <path d={`M8 11V7a4 4 0 0 1 ${open > 0.5 ? "7.5-2" : "8 0v4"}`} />
    <circle cx="12" cy="16" r="1.3" fill={col} />
  </svg>
);
const KeyIcon: React.FC<{ size: number; col: string; stroke?: number }> = ({ size, col, stroke = 2 }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth={stroke} strokeLinecap="round" strokeLinejoin="round">
    <circle cx="7.5" cy="15.5" r="4.5" />
    <path d="M10.7 12.3L20 3M16 7l3 3M14 9l2 2" />
  </svg>
);
const Check: React.FC<{ size: number; col: string }> = ({ size, col }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="3" strokeLinecap="round" strokeLinejoin="round"><path d="M4 12.5l5 5L20 6.5" /></svg>
);
const Cross: React.FC<{ size: number; col: string }> = ({ size, col }) => (
  <svg width={size} height={size} viewBox="0 0 24 24" fill="none" stroke={col} strokeWidth="3" strokeLinecap="round"><path d="M6 6l12 12M18 6L6 18" /></svg>
);

/** small phone card with a chat bubble */
const Phone: React.FC<{ x: number; y: number; w: number; h: number; name: string; msg: string; glow?: number; side: "l" | "r" }> = ({ x, y, w, h, name, msg, glow = 0, side }) => (
  <div style={{ position: "absolute", left: x, top: y, width: w, height: h, ...card(glow), borderRadius: 34, padding: "22px 20px", boxSizing: "border-box" }}>
    <div style={{ display: "flex", alignItems: "center", gap: 12 }}>
      <div style={{ width: 40, height: 40, borderRadius: 40, background: side === "l" ? c.accent : c.alt }} />
      <Mono size={22} color={c.text} weight={700} spacing={2}>{name}</Mono>
    </div>
    <div style={{ marginTop: 26, display: "flex", justifyContent: side === "l" ? "flex-end" : "flex-start" }}>
      <div style={{ background: side === "l" ? alpha(c.accent, 0.18) : ink(0.08), border: `1.5px solid ${side === "l" ? alpha(c.accent, 0.5) : ink(0.14)}`, borderRadius: 18, padding: "14px 16px", fontFamily: brand.font.sans, fontWeight: 700, fontSize: 30, color: c.text, lineHeight: 1.15 }}>
        {msg}
      </div>
    </div>
    <div style={{ position: "absolute", left: 20, right: 20, bottom: 20, display: "flex", alignItems: "center", gap: 8 }}>
      <LockIcon size={22} col={c.accent} />
      <Mono size={17} color={c.muted} spacing={1}>end-to-end</Mono>
    </div>
  </div>
);

/* ------------------------------------------------------------------ 01 hook */
export const Hook: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("hook");
  const tSrv = at("message");
  const tNahi = at("nahi");
  // packet travels you -> server -> dost, looping
  const loop = (f % 60) / 60;
  const px = lerp(330, 750, loop);
  const inServer = px > 400 && px < 680;
  const serverGlow = 0.35 + 0.35 * prog(f, tSrv - 4, 10);
  const deny = pop(f, tNahi - 6, 200, 12);
  return (
    <>
      <Headline kicker="01 / END-TO-END" title="WhatsApp bhi" accent="nahi parh sakta" p={1} />
      <Phone x={60} y={560} w={250} h={330} name="AAP" msg="Kal 7 baje?" side="l" glow={0.25} />
      <Phone x={770} y={560} w={250} h={330} name="DOST" msg="Kal 7 baje?" side="r" />
      {/* wire */}
      <div style={{ position: "absolute", left: 300, right: 300, top: 724, height: 4, background: `linear-gradient(90deg, ${alpha(c.accent, 0.6)}, ${alpha(c.alt, 0.6)})`, borderRadius: 2 }} />
      {/* server */}
      <div style={{ position: "absolute", left: 345, top: 520, width: 390, height: 410, ...card(serverGlow), padding: "24px 26px", boxSizing: "border-box", background: `linear-gradient(180deg, ${c.bg2}, ${c.bg})` }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.text} weight={700} spacing={3}>SERVER</Mono>
          <LockIcon size={40} col={c.accent} />
        </div>
        <div style={{ marginTop: 18, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 30, lineHeight: 1.35, color: alpha(c.accent, 0.9), wordBreak: "break-all" }}>
          {cipher(12, f, 1)}<br />{cipher(12, f, 2)}<br />{cipher(12, f, 3)}<br />{cipher(9, f, 4)}
        </div>
        <div style={{ position: "absolute", left: 26, right: 26, bottom: 24, display: "flex", justifyContent: "center" }}>
          <Badge text="CAN'T READ IT" col={c.red} size={24} solid={deny > 0.5} />
        </div>
      </div>
      {/* packet */}
      {!inServer && (
        <div style={{ position: "absolute", left: px - 22, top: 704, width: 44, height: 44, borderRadius: 44, background: c.accent, boxShadow: `0 0 26px ${alpha(c.accent, 0.8)}`, display: "flex", alignItems: "center", justifyContent: "center" }}>
          <LockIcon size={26} col={c.bg} stroke={2.6} />
        </div>
      )}
      {/* what the server sees */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 980, ...card(0.15), padding: "22px 30px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} spacing={3}>SERVER KO DIKHTA HAI</Mono>
        <div style={{ marginTop: 10, fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.text, letterSpacing: 1 }}>
          “{cipher(18, f, 9, 3)}”
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- 02 problem */
export const Problem: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("problem");
  const pL = pop(f, at("lock") - 6, 190, 12);
  const pK = pop(f, at("chabi") - 6, 190, 12);
  const Q: React.FC<{ p: number; icon: React.ReactNode; label: string; x: number; col: string }> = ({ p, icon, label, x, col }) => (
    <div style={{ position: "absolute", left: x, top: 520, width: 450, height: 600, ...card(p * 0.5, col), opacity: p, transform: `scale(${lerp(0.85, 1, p)})`, display: "flex", flexDirection: "column", alignItems: "center", justifyContent: "center", gap: 30 }}>
      <div style={{ position: "relative" }}>
        {icon}
        <div style={{ position: "absolute", right: -40, top: -30, fontFamily: brand.font.serif, fontStyle: "italic", fontSize: 150, color: col, lineHeight: 1 }}>?</div>
      </div>
      <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 46, color: c.text, textAlign: "center", letterSpacing: -1, lineHeight: 1.1, padding: "0 20px" }}>{label}</div>
    </div>
  );
  return (
    <>
      <Headline kicker="02 / THE QUESTION" title="Lock" accent="aur chabi?" p={prog(f, 0, 14)} />
      <Q p={pL} x={60} col={c.accent} icon={<LockIcon size={210} col={c.accent} stroke={1.6} />} label="Lock kaun lagata hai?" />
      <Q p={pK} x={570} col={c.alt} icon={<KeyIcon size={210} col={c.alt} stroke={1.6} />} label="Chabi kahan hai?" />
    </>
  );
};

/* ------------------------------------------------------------------ 03 keys */
export const Keys: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("keys");
  const tKeys = at("keys"), tPub = at("public"), tPriv = at("private"), tOut = at("bahar");
  const pPhone = prog(f, 0, 14);
  const pPub = pop(f, tKeys - 4, 190, 12);
  const pPriv = pop(f, tKeys + 4, 190, 12);
  const share = prog(f, tPub, 22);
  const privGlow = prog(f, tPriv - 4, 10);
  const block = pop(f, tOut - 6, 200, 12);
  const contacts = ["DOST", "GROUP", "KOI BHI"];
  return (
    <>
      <Headline kicker="03 / TWO KEYS" title="Har phone," accent="do keys" p={prog(f, 0, 14)} />
      {/* phone */}
      <div style={{ position: "absolute", left: 60, top: 480, width: 470, height: 780, ...card(privGlow * 0.5, c.red), borderRadius: 50, opacity: pPhone, padding: "36px 30px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.muted} weight={700} spacing={4}>AAP KA PHONE</Mono>
        <div style={{ marginTop: 40, ...card(0.3), padding: "26px 24px", opacity: pPub, transform: `scale(${lerp(0.8, 1, pPub)})`, display: "flex", alignItems: "center", gap: 20 }}>
          <KeyIcon size={70} col={c.accent} />
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>Public key</div>
            <Mono size={20} color={c.accent} weight={700}>SHARE KARO</Mono>
          </div>
        </div>
        <div style={{ marginTop: 34, ...card(privGlow * 0.6, c.red), padding: "26px 24px", opacity: pPriv, transform: `scale(${lerp(0.8, 1, pPriv)})`, display: "flex", alignItems: "center", gap: 20 }}>
          <KeyIcon size={70} col={c.red} />
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.text }}>Private key</div>
            <Mono size={20} color={c.red} weight={700}>SIRF IS PHONE PE</Mono>
          </div>
        </div>
        <div style={{ position: "absolute", left: 30, right: 30, bottom: 40, display: "flex", justifyContent: "center", opacity: block }}>
          <Badge text="NEVER LEAVES" col={c.red} size={26} solid p={block} />
        </div>
      </div>
      {/* private key trying to leave -> blocked */}
      <div style={{ position: "absolute", left: 540, top: 900, width: 120, height: 4, background: alpha(c.red, 0.7 * block), borderRadius: 2 }} />
      <div style={{ position: "absolute", left: 650, top: 866, opacity: block, transform: `scale(${lerp(0.5, 1, block)})` }}><Cross size={72} col={c.red} /></div>
      {/* contacts receiving public key copies */}
      {contacts.map((name, i) => {
        const p = prog(f, tPub + i * 6, 14);
        return (
          <div key={name} style={{ position: "absolute", left: 600 + (1 - p) * -120, top: 520 + i * 108, width: 420, height: 88, ...card(p * 0.3), opacity: p, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 24px", boxSizing: "border-box" }}>
            <Mono size={26} color={c.text} weight={700} spacing={3}>{name}</Mono>
            <KeyIcon size={44} col={c.accent} />
          </div>
        );
      })}
      <div style={{ position: "absolute", left: 600, top: 860, width: 420, textAlign: "center", opacity: share * (1 - block) }}>
        <Mono size={22} color={c.accent} spacing={3}>PUBLIC = SAB KE LIYE</Mono>
      </div>
    </>
  );
};

/* ---------------------------------------------------------------- 04 secret */
export const Secret: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("secret");
  const tMix = at("mila"), tSec = at("secret"), tNet = at("network"), tGo = at("jata");
  const mix = prog(f, tMix - 2, 18);
  const sec = pop(f, tSec - 6, 190, 12);
  const net = prog(f, tNet - 6, 12);
  const no = pop(f, tGo - 6, 210, 12);
  const Col: React.FC<{ x: number; who: string; a: [string, string]; b: [string, string] }> = ({ x, who, a, b }) => (
    <div style={{ position: "absolute", left: x, top: 480, width: 450, height: 560, ...card(sec * 0.5), padding: "26px 26px", boxSizing: "border-box" }}>
      <Mono size={24} color={c.text} weight={700} spacing={4}>{who}</Mono>
      {[a, b].map(([label, col], i) => (
        <React.Fragment key={label}>
          {i === 1 && <div style={{ textAlign: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.accent, lineHeight: 1, margin: "8px 0", opacity: 0.4 + 0.6 * mix }}>+</div>}
          <div style={{ marginTop: i === 0 ? 22 : 0, display: "flex", alignItems: "center", gap: 14, padding: "12px 18px", borderRadius: 18, background: alpha(col, 0.1 + 0.08 * mix), border: `1.5px solid ${alpha(col, 0.5 + 0.4 * mix)}` }}>
            <KeyIcon size={38} col={col} />
            <span style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 30, color: c.text }}>{label}</span>
          </div>
        </React.Fragment>
      ))}
      <div style={{ marginTop: 6, textAlign: "center", fontFamily: brand.font.sans, fontWeight: 800, fontSize: 40, color: c.muted, opacity: mix }}>↓</div>
      <div style={{ marginTop: 10, padding: "20px 0", borderRadius: 22, background: alpha(c.accent, 0.16), border: `2px solid ${c.accent}`, textAlign: "center", opacity: sec, transform: `scale(${lerp(0.7, 1, sec)})`, boxShadow: `0 0 ${36 * sec}px ${alpha(c.accent, 0.4)}` }}>
        <Mono size={22} color={c.accent} weight={700} spacing={4}>SECRET</Mono>
        <div style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 44, color: c.text, marginTop: 6 }}>7F3A·91C4</div>
      </div>
    </div>
  );
  return (
    <>
      <Headline kicker="04 / KEY EXCHANGE" title="Ek hi" accent="secret" p={prog(f, 0, 14)} />
      <Col x={60} who="AAP" a={["Aap ki private", c.red]} b={["Dost ki public", c.alt]} />
      <Col x={570} who="DOST" a={["Dost ki private", c.red]} b={["Aap ki public", c.alt]} />
      <div style={{ position: "absolute", left: 480, top: 990, width: 120, textAlign: "center", opacity: sec }}>
        <Badge text="SAME" col={c.accent} size={22} solid p={sec} />
      </div>
      {/* network line */}
      <div style={{ position: "absolute", left: 60, right: 60, top: 1090, height: 150, ...card(0), opacity: net, padding: "18px 28px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} spacing={3}>NETWORK PE JAATA HAI</Mono>
        <div style={{ display: "flex", alignItems: "center", gap: 18, marginTop: 16 }}>
          <Badge text="PUBLIC KEYS ✓" col={c.alt} size={24} />
          <div style={{ position: "relative" }}>
            <Badge text="SECRET" col={c.red} size={24} />
            <div style={{ position: "absolute", left: -6, right: -6, top: "50%", height: 4, background: c.red, transform: `scaleX(${no}) rotate(-8deg)` }} />
          </div>
          <span style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 34, color: c.red, opacity: no }}>kabhi nahi</span>
        </div>
      </div>
    </>
  );
};

/* ------------------------------------------------------------------ 05 lock */
export const Lock: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("lock");
  const tLock = at("lock"), tSig = at("signal"), tYear = at("2016"), tOn = at("on");
  const lockP = prog(f, tLock - 6, 16);
  const sig = pop(f, tSig - 6, 190, 12);
  const yr = pop(f, tYear - 6, 200, 12);
  const per = pop(f, at("personal") - 6, 200, 12);
  const on = pop(f, tOn - 6, 200, 12);
  const plain = "Kal 7 baje milte hain";
  const enc = cipher(plain.length, f, 5, 3);
  const shown = plain.split("").map((ch, i) => (i / plain.length < lockP ? enc[i] : ch)).join("");
  return (
    <>
      <Headline kicker="05 / LOCK" title="Message" accent="lock" p={prog(f, 0, 14)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 470, height: 300, ...card(lockP * 0.5), padding: "26px 32px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={22} color={c.muted} spacing={3}>{lockP < 0.98 ? "MESSAGE" : "LOCKED MESSAGE"}</Mono>
          <div style={{ display: "flex", alignItems: "center", gap: 10 }}>
            <KeyIcon size={40} col={c.accent} />
            <Mono size={22} color={c.accent} weight={700} spacing={2}>SECRET 7F3A·91C4</Mono>
          </div>
        </div>
        <div style={{ marginTop: 34, fontFamily: lockP > 0.02 ? brand.font.mono : brand.font.sans, fontWeight: 800, fontSize: 56, color: lockP > 0.98 ? c.accent : c.text, letterSpacing: lockP > 0.02 ? 0 : -1, whiteSpace: "nowrap" }}>
          {shown}
        </div>
        <div style={{ position: "absolute", right: 30, bottom: 24, transform: `scale(${lerp(0.6, 1, lockP)})`, opacity: lockP }}>
          <LockIcon size={64} col={c.accent} open={1 - lockP} />
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 820, height: 420, ...card(sig * 0.6), opacity: sig, transform: `translateY(${(1 - sig) * 40}px)`, padding: "34px 36px", boxSizing: "border-box" }}>
        <Mono size={24} color={c.muted} spacing={4}>IS SYSTEM KA NAAM</Mono>
        <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 92, color: c.text, letterSpacing: -3, marginTop: 10, lineHeight: 1 }}>
          Signal <span style={{ fontFamily: brand.font.serif, fontStyle: "italic", fontWeight: 400, color: c.accent }}>Protocol</span>
        </div>
        <div style={{ display: "flex", gap: 16, marginTop: 44, flexWrap: "wrap" }}>
          <Badge text="SINCE APRIL 2016" col={c.alt} size={26} p={yr} />
          <Badge text="ON BY DEFAULT" col={c.accent} size={26} solid p={on} />
          <Badge text="PERSONAL CHATS" col={c.accent} size={26} p={per} />
        </div>
      </div>
    </>
  );
};

/* --------------------------------------------------------------- 06 ratchet */
export const Ratchet: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("ratchet");
  const tCh = at("badal"), tLeak = at("leak"), tSafe = at("safe");
  const leak = pop(f, tLeak - 6, 200, 12);
  const safe = prog(f, tSafe - 6, 12);
  const N = 5;
  const msgs = ["Salam", "Kahan ho?", "Kal 7 baje?", "OK", "Pakka"];
  return (
    <>
      <Headline kicker="06 / NEW KEY, EVERY MESSAGE" title="Key" accent="badal jati hai" p={prog(f, 0, 14)} />
      {Array.from({ length: N }, (_, i) => {
        const p = pop(f, 6 + i * Math.max(4, Math.floor((tCh + 6) / N)), 190, 12);
        const isLeak = i === N - 1;
        const col = isLeak && leak > 0.3 ? c.red : c.accent;
        const y = 480 + i * 156;
        return (
          <React.Fragment key={i}>
            <div style={{ position: "absolute", left: 60, top: y, width: 600, height: 128, ...card(isLeak ? leak * 0.7 : safe * 0.35, col), opacity: p, transform: `translateX(${(1 - p) * -60}px)`, display: "flex", alignItems: "center", gap: 22, padding: "0 26px", boxSizing: "border-box" }}>
              <KeyIcon size={56} col={col} />
              <div>
                <Mono size={24} color={col} weight={700} spacing={3}>{`KEY ${i + 1}`}</Mono>
                <div style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 32, color: c.text }}>{msgs[i]}</div>
              </div>
            </div>
            <div style={{ position: "absolute", left: 690, top: y + 30, opacity: isLeak ? leak : safe }}>
              {isLeak ? <Badge text="LEAKED" col={c.red} size={28} solid p={leak} /> : <Badge text="STILL SAFE" col={c.accent} size={28} p={safe} />}
            </div>
            {i < N - 1 && <div style={{ position: "absolute", left: 104, top: y + 128, width: 4, height: 28, background: alpha(c.accent, 0.5 * p) }} />}
          </React.Fragment>
        );
      })}
    </>
  );
};

/* ---------------------------------------------------------------- 07 verify */
export const Verify: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("verify");
  const tEnc = at("encryption"), t60 = at("60"), tSame = at("same");
  const path = prog(f, tEnc - 6, 12);
  const same = pop(f, tSame - 6, 200, 12);
  const digits = Array.from({ length: 12 }, (_, g) => Array.from({ length: 5 }, (_, k) => Math.floor(rnd(g * 5 + k + 11) * 10)).join(""));
  const Grid: React.FC<{ x: number; who: string }> = ({ x, who }) => (
    <div style={{ position: "absolute", left: x, top: 640, width: 450, height: 520, ...card(same * 0.6, c.accent), padding: "24px 26px", boxSizing: "border-box" }}>
      <Mono size={22} color={c.text} weight={700} spacing={3}>{who}</Mono>
      <div style={{ display: "grid", gridTemplateColumns: "1fr 1fr 1fr", rowGap: 18, columnGap: 10, marginTop: 24 }}>
        {digits.map((d, i) => (
          <span key={i} style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.text, opacity: prog(f, t60 - 6 + i * 1.5, 6), textAlign: "center" }}>{d}</span>
        ))}
      </div>
      <div style={{ position: "absolute", left: 0, right: 0, bottom: 22, display: "flex", justifyContent: "center", opacity: prog(f, t60 + 10, 10) }}>
        <Mono size={20} color={c.muted} spacing={2}>60 DIGITS</Mono>
      </div>
    </div>
  );
  return (
    <>
      <Headline kicker="07 / VERIFY" title="60 digit" accent="code" p={prog(f, 0, 14)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 480, height: 110, ...card(path * 0.3), opacity: path, display: "flex", alignItems: "center", gap: 16, padding: "0 28px", boxSizing: "border-box" }}>
        <Mono size={28} color={c.muted} spacing={1}>Contact info</Mono>
        <Mono size={28} color={c.muted}>›</Mono>
        <Mono size={28} color={c.accent} weight={700} spacing={1}>Encryption</Mono>
        <div style={{ marginLeft: "auto" }}><LockIcon size={44} col={c.accent} /></div>
      </div>
      <Grid x={60} who="AAP KA PHONE" />
      <Grid x={570} who="DOST KA PHONE" />
      <div style={{ position: "absolute", left: 0, right: 0, top: 1180, display: "flex", justifyContent: "center", alignItems: "center", gap: 14, opacity: same, transform: `scale(${lerp(0.7, 1, same)})` }}>
        <Check size={50} col={c.accent} />
        <Badge text="SAME = BEECH MEIN KOI NAHI" col={c.accent} size={28} solid p={same} />
      </div>
    </>
  );
};

/* ----------------------------------------------------------------- 08 twist */
export const Twist: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("twist");
  const tKis = at("kis"), tKab = at("kab"), tMeta = at("metadata");
  const rows: { k: string; v: string; t: number; hidden?: boolean }[] = [
    { k: "MESSAGE", v: "", t: 4, hidden: true },
    { k: "KIS SE", v: "+92 3•• •••• 417", t: tKis - 4 },
    { k: "KAB", v: "Raat 11:42 · 3 min", t: tKab - 4 },
  ];
  return (
    <>
      <Headline kicker="08 / THE TWIST" title="Phir bhi" accent="pata hai" p={prog(f, 0, 14)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 480, height: 560, ...card(0.2), padding: "28px 32px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", justifyContent: "space-between", alignItems: "center" }}>
          <Mono size={24} color={c.text} weight={700} spacing={4}>WHATSAPP SERVER LOG</Mono>
          <Mono size={18} color={c.muted} spacing={2}>ILLUSTRATION</Mono>
        </div>
        {rows.map((r, i) => {
          const p = pop(f, r.t, 190, 12);
          return (
            <div key={r.k} style={{ marginTop: i === 0 ? 30 : 22, height: 116, borderRadius: 20, background: r.hidden ? ink(0.04) : alpha(c.amber, 0.1), border: `1.5px solid ${r.hidden ? ink(0.12) : alpha(c.amber, 0.6)}`, display: "flex", alignItems: "center", justifyContent: "space-between", padding: "0 26px", opacity: p, transform: `translateX(${(1 - p) * 60}px)` }}>
              <Mono size={24} color={c.muted} weight={700} spacing={3}>{r.k}</Mono>
              {r.hidden ? (
                <div style={{ display: "flex", alignItems: "center", gap: 14 }}>
                  <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 34, color: c.muted }}>{cipher(8, f, 21, 4)}</span>
                  <LockIcon size={44} col={c.accent} />
                </div>
              ) : (
                <span style={{ fontFamily: brand.font.mono, fontWeight: 700, fontSize: 36, color: c.amber }}>{r.v}</span>
              )}
            </div>
          );
        })}
      </div>
      <StampSlam text="METADATA" at={tMeta - 6} top={1090} rotate={-6} />
    </>
  );
};

/* ---------------------------------------------------------------- 09 backup */
export const Backup: React.FC = () => {
  const f = useCurrentFrame();
  const at = useAt("backup");
  const tNahi = at("nahi"), tOn = at("on");
  const bad = pop(f, tNahi - 6, 200, 12);
  const on = prog(f, tOn - 2, 10);
  return (
    <>
      <Headline kicker="09 / BACKUP" title="Backup" accent="bhi lock karo" p={prog(f, 0, 14)} />
      <div style={{ position: "absolute", left: 60, right: 60, top: 480, height: 380, ...card(on > 0.5 ? 0.5 : bad * 0.5, on > 0.5 ? c.accent : c.red), padding: "28px 32px", boxSizing: "border-box" }}>
        <div style={{ display: "flex", alignItems: "center", gap: 22 }}>
          <svg width="96" height="96" viewBox="0 0 24 24" fill="none" stroke={c.alt} strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round"><path d="M17.5 19a4.5 4.5 0 0 0 .5-8.97A6 6 0 0 0 6.34 9.1 4 4 0 0 0 6.5 19z" /></svg>
          <div>
            <div style={{ fontFamily: brand.font.sans, fontWeight: 800, fontSize: 48, color: c.text, letterSpacing: -1 }}>Google Drive / iCloud</div>
            <Mono size={22} color={c.muted} spacing={2}>CHAT BACKUP</Mono>
          </div>
        </div>
        <div style={{ marginTop: 40, display: "flex", alignItems: "center", gap: 20 }}>
          <LockIcon size={64} col={on > 0.5 ? c.accent : c.red} open={on > 0.5 ? 0 : 1} />
          <div style={{ opacity: on > 0.5 ? 0 : bad, position: on > 0.5 ? "absolute" : "relative" }}>
            <Badge text="END-TO-END: NAHI" col={c.red} size={30} solid p={bad} />
          </div>
          <div style={{ opacity: on }}>
            {on > 0.5 && <Badge text="END-TO-END: ON" col={c.accent} size={30} solid p={on} />}
          </div>
        </div>
      </div>
      <div style={{ position: "absolute", left: 60, right: 60, top: 900, height: 300, ...card(on * 0.4), padding: "26px 32px", boxSizing: "border-box" }}>
        <Mono size={22} color={c.muted} spacing={2}>Settings › Chats › Chat backup</Mono>
        <div style={{ display: "flex", alignItems: "center", justifyContent: "space-between", marginTop: 34 }}>
          <div style={{ fontFamily: brand.font.sans, fontWeight: 700, fontSize: 38, color: c.text, lineHeight: 1.15 }}>End-to-end<br />encrypted backup</div>
          <div style={{ width: 150, height: 80, borderRadius: 80, background: on > 0.5 ? c.accent : ink(0.16), position: "relative", boxShadow: on > 0.5 ? `0 0 30px ${alpha(c.accent, 0.5)}` : "none" }}>
            <div style={{ position: "absolute", top: 8, left: lerp(8, 78, on), width: 64, height: 64, borderRadius: 64, background: c.text }} />
          </div>
        </div>
      </div>
    </>
  );
};

/* ----------------------------------------------------------------- 10 recap */
export const Recap: React.FC = () => {
  const at = useAt("recap");
  return (
    <RecapRows
      kicker="10 / RECAP"
      title="Chaar"
      accent="baatein"
      rows={[
        { at: at("phone"), n: "1", t: "KEYS PHONE PE", s: "private key bahar nahi jati", col: c.accent },
        { at: at("travel"), n: "2", t: "SECRET TRAVEL NAHI KARTA", s: "dono phones khud banate hain", col: c.accent },
        { at: at("key"), n: "3", t: "HAR MESSAGE NAYI KEY", s: "purane messages safe", col: c.alt },
        { at: at("backup"), n: "4", t: "BACKUP KHUD LOCK KARO", s: "Settings › Chats › Chat backup", col: c.amber },
      ]}
    />
  );
};

/* -------------------------------------------------------------------- 11 cta */
export const Cta: React.FC = () => {
  const at = useAt("cta");
  return <CtaScene kicker="11 / AAP KI BAARI" line1="Aap ka backup" accent="encrypted hai?" typedText="Haan, abhi on kiya" tComment={at("comment")} tFollow={at("follow")} />;
};
