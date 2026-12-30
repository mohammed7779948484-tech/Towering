import React from 'react';
import {C} from '../lib/brand';

// Drawings for the before-Ramadan films (days 22, 24, 27, 29). Flat and illustrative only:
// no real home, no before/after photo of a real job. `uid` keeps SVG clip ids unique when two
// copies are on screen during a crossfade.

const DULL = '#BDB6AA';
const SHINY = '#F5F2EC';
const GLASS = '#CFE0F0';

/** Generic crescent and a hanging lantern (geometric, no brand or event mark). `glow` 0..1. */
export const Lantern: React.FC<{width?: number; glow?: number; swing?: number}> = ({width = 300, glow = 1, swing = 0}) => (
  <svg width={width} height={(width * 520) / 300} viewBox="0 0 300 520" style={{overflow: 'visible', flex: 'none'}}>
    <g transform={`rotate(${swing} 150 0)`}>
      <line x1={150} y1={0} x2={150} y2={110} stroke={C.orangeSoft} strokeWidth={5} />
      <circle cx={150} cy={118} r={14} fill="none" stroke={C.orange} strokeWidth={7} />
      <path d="M150 132 L230 200 H70 Z" fill={C.orange} />
      <rect x={80} y={200} width={140} height={16} rx={6} fill={C.white} />
      {/* body */}
      <path d="M86 216 H214 L232 380 H68 Z" fill={C.deep} stroke={C.white} strokeWidth={8} strokeLinejoin="round" />
      <path d="M110 230 H190 L202 366 H98 Z" fill={C.orange} opacity={0.25 + 0.65 * glow} />
      <line x1={150} y1={222} x2={150} y2={374} stroke={C.white} strokeWidth={6} />
      <path d="M104 300 H196" stroke={C.white} strokeWidth={6} />
      <circle cx={150} cy={318} r={16} fill={C.white} opacity={0.5 + 0.5 * glow} />
      <rect x={60} y={380} width={180} height={20} rx={8} fill={C.white} />
      <path d="M90 400 H210 L180 440 H120 Z" fill={C.orange} />
      <circle cx={150} cy={456} r={12} fill={C.orange} />
    </g>
  </svg>
);

export const Crescent: React.FC<{size?: number}> = ({size = 140}) => (
  <svg width={size} height={size} viewBox="0 0 100 100" style={{flex: 'none'}}>
    <path d="M62 8 A44 44 0 1 0 92 72 A36 36 0 1 1 62 8 Z" fill={C.white} />
    <path d="M78 22 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3 l8 -3 z" fill={C.orangeSoft} />
  </svg>
);

const Spark: React.FC<{x: number; y: number; s: number}> = ({x, y, s}) => (
  <path transform={`translate(${x} ${y}) scale(${s})`} d="M0 -30 L7 -7 L30 0 L7 7 L0 30 L-7 7 L-30 0 L-7 -7 Z" fill={C.white} />
);

// Deterministic dust specks on glass.
const specks = Array.from({length: 60}, (_, i) => {
  const a = Math.sin(i * 12.9898) * 43758.5453;
  const b = Math.sin(i * 78.233) * 12345.6789;
  return {x: 130 + (a - Math.floor(a)) * 640, y: 60 + (b - Math.floor(b)) * 330, r: 3 + ((i * 7) % 7)};
});

const FLOOR = 'M160 470 L740 470 L1020 900 L-120 900 Z';
const xAt = (x0: number, y: number) => 450 + (x0 - 450) * (1 + 1.3 * ((y - 470) / 430));

const FloorTiles: React.FC<{fill: string; gloss: number}> = ({fill, gloss}) => (
  <g>
    <path d={FLOOR} fill={fill} />
    <g fill="none" stroke="#8C8478" strokeWidth={3} opacity={0.4} strokeLinecap="round">
      <path d="M230 530 q60 -20 110 10 t120 0" />
      <path d="M540 610 q50 30 120 0 t90 30" />
      <path d="M60 800 q80 -40 170 0 t160 -20" />
    </g>
    <g stroke="#9E978B" strokeWidth={3} opacity={0.7}>
      {[520, 590, 690, 820].map((y) => (
        <line key={y} x1={xAt(160, y)} y1={y} x2={xAt(740, y)} y2={y} />
      ))}
      {[160, 276, 392, 508, 624, 740].map((x) => (
        <line key={x} x1={x} y1={470} x2={xAt(x, 900)} y2={900} />
      ))}
    </g>
    <g opacity={gloss}>
      <path d="M520 480 L600 480 L700 900 L560 900 Z" fill={C.white} opacity={0.7} />
      <path d="M260 480 L300 480 L200 900 L130 900 Z" fill={C.white} opacity={0.45} />
    </g>
  </g>
);

/**
 * What a guest sees on entering: a big window (glass) over a woven band and a floor in perspective.
 * `glass` 0..1 sweeps a squeegee right to left and clears the dust behind it (1 = all clean).
 * `floor` 0..1 sweeps a polisher right to left and shines the floor behind it.
 */
export const GuestView: React.FC<{glass?: number; floor?: number; t?: number; width?: number; uid?: string; tools?: boolean}> = ({
  glass = 0,
  floor = 0,
  t = 0,
  width = 860,
  uid = 'gv',
  tools = true,
}) => {
  const gx = 800 - glass * 700; // squeegee x
  const fx = 900 - floor * 820; // polisher x
  return (
    <svg width={width} height={width} viewBox="0 0 900 900" style={{overflow: 'hidden', borderRadius: 44, flex: 'none'}}>
      <defs>
        <clipPath id={`${uid}-glass`}>
          <rect x={gx} y={0} width={900} height={470} />
        </clipPath>
        <clipPath id={`${uid}-floor`}>
          <path d={FLOOR} />
        </clipPath>
        <clipPath id={`${uid}-shine`}>
          <rect x={fx} y={460} width={1200} height={460} />
        </clipPath>
      </defs>
      <rect width={900} height={470} fill="#E4E9EF" />
      {/* window: sky glass, dust film on top until wiped */}
      <rect x={110} y={44} width={680} height={364} rx={10} fill={GLASS} />
      <g opacity={0.9}>
        <path d="M200 400 L330 50 L390 50 L260 400 Z" fill={C.white} opacity={0.35} />
        <path d="M560 400 L690 50 L720 50 L590 400 Z" fill={C.white} opacity={0.3} />
      </g>
      {/* dust film shown only left of the squeegee (not yet wiped) */}
      {glass < 1 ? (
        <g>
          <clipPath id={`${uid}-dirty`}>
            <rect x={0} y={0} width={Math.max(0, gx)} height={470} />
          </clipPath>
          <g clipPath={`url(#${uid}-dirty)`}>
            <rect x={110} y={44} width={680} height={364} fill="#C7C8C0" />
            {specks.map((s, i) => (
              <circle key={i} cx={s.x} cy={s.y} r={s.r} fill="#8A7E6E" opacity={0.7} />
            ))}
            <g stroke="#A99E8E" strokeWidth={6} strokeLinecap="round" opacity={0.7}>
              <path d="M180 120 q60 40 140 10" fill="none" />
              <path d="M470 300 q70 -30 160 20" fill="none" />
            </g>
          </g>
          {/* fresh clean glass right of the squeegee */}
          <g clipPath={`url(#${uid}-glass)`}>
            <rect x={110} y={44} width={680} height={364} fill={GLASS} />
            <path d="M560 400 L690 50 L720 50 L590 400 Z" fill={C.white} opacity={0.45} />
          </g>
        </g>
      ) : null}
      {/* frame and mullions */}
      <rect x={110} y={44} width={680} height={364} rx={10} fill="none" stroke={C.white} strokeWidth={16} />
      <line x1={450} y1={44} x2={450} y2={408} stroke={C.white} strokeWidth={12} />
      <line x1={110} y1={226} x2={790} y2={226} stroke={C.white} strokeWidth={10} />
      {/* squeegee */}
      {tools && glass > 0 && glass < 1 ? (
        <g transform={`translate(${gx} ${140 + Math.sin(t / 4) * 40})`}>
          <rect x={-10} y={-90} width={20} height={180} rx={8} fill={C.navy} />
          <rect x={-4} y={-90} width={8} height={180} fill="#0A1E34" />
          <line x1={10} y1={0} x2={110} y2={50} stroke={C.orange} strokeWidth={22} strokeLinecap="round" />
        </g>
      ) : null}
      {/* woven band */}
      <rect x={0} y={430} width={900} height={40} fill={C.navy} />
      {Array.from({length: 23}, (_, i) => (
        <path key={i} d={`M${i * 40} 450 l20 -14 l20 14 l-20 14 z`} fill={i % 3 === 0 ? C.white : C.orange} />
      ))}
      {/* floor */}
      <g clipPath={`url(#${uid}-floor)`}>
        <FloorTiles fill={DULL} gloss={0} />
        <g clipPath={floor >= 1 ? undefined : `url(#${uid}-shine)`} opacity={floor > 0 ? 1 : 0}>
          <FloorTiles fill={SHINY} gloss={1} />
        </g>
      </g>
      {floor >= 1 || glass >= 1 ? (
        <g opacity={1}>
          {glass >= 1 ? <Spark x={640} y={120} s={1} /> : null}
          {floor >= 1 ? (
            <>
              <Spark x={600} y={640} s={1} />
              <Spark x={260} y={760} s={0.7} />
            </>
          ) : null}
        </g>
      ) : null}
      {/* polisher */}
      {tools && floor > 0 && floor < 1 ? (
        <g transform={`translate(${fx} ${760 + Math.sin(t / 2) * 3})`}>
          <ellipse cx={0} cy={36} rx={140} ry={38} fill="#0A1E34" opacity={0.25} />
          <line x1={10} y1={0} x2={140} y2={-260} stroke="#8496AA" strokeWidth={22} strokeLinecap="round" />
          <line x1={95} y1={-278} x2={195} y2={-232} stroke={C.navy} strokeWidth={30} strokeLinecap="round" />
          <ellipse cx={0} cy={20} rx={130} ry={32} fill={C.orange} />
          <path d="M-120 0 Q0 -56 120 0 L120 16 Q0 -38 -120 16 Z" fill={C.navy} />
          <rect x={-120} y={0} width={240} height={20} fill={C.navy} />
        </g>
      ) : null}
    </svg>
  );
};

/** Small square swatch of a surface (marble, porcelain, glass) for the "method by surface" row. */
export const SurfaceSwatch: React.FC<{kind: 'marble' | 'porcelain' | 'glass'; size?: number}> = ({kind, size = 200}) => (
  <svg width={size} height={size} viewBox="0 0 200 200" style={{flex: 'none'}}>
    <rect width={200} height={200} rx={30} fill={kind === 'glass' ? GLASS : kind === 'marble' ? SHINY : '#D8D4CC'} />
    {kind === 'marble' ? (
      <g fill="none" stroke="#8C8478" strokeWidth={5} strokeLinecap="round" opacity={0.6}>
        <path d="M20 60 q40 -20 80 6 t80 -6" />
        <path d="M24 140 q40 26 90 0 t70 14" />
      </g>
    ) : null}
    {kind === 'porcelain' ? (
      <g stroke="#9E978B" strokeWidth={5}>
        <line x1={100} y1={0} x2={100} y2={200} />
        <line x1={0} y1={100} x2={200} y2={100} />
      </g>
    ) : null}
    {kind === 'glass' ? (
      <g>
        <path d="M40 190 L120 10 L150 10 L70 190 Z" fill={C.white} opacity={0.6} />
        <rect x={6} y={6} width={188} height={188} rx={26} fill="none" stroke={C.white} strokeWidth={12} />
      </g>
    ) : null}
  </svg>
);

/** A two-storey house front: ground-floor glass is reachable (check), the high glass is not unless access is safe (!). */
export const HeightAccess: React.FC<{width?: number; p?: number; warn?: number}> = ({width = 420, p = 1, warn = 1}) => (
  <svg width={width} height={(width * 560) / 420} viewBox="0 0 420 560" style={{flex: 'none', overflow: 'visible'}}>
    <rect x={30} y={40} width={360} height={500} rx={14} fill={C.white} />
    <rect x={30} y={500} width={360} height={40} fill="#C9D4DF" />
    {/* high glass */}
    <rect x={70} y={80} width={280} height={170} rx={8} fill={GLASS} stroke={C.navy} strokeWidth={6} />
    <line x1={210} y1={80} x2={210} y2={250} stroke={C.navy} strokeWidth={5} />
    {/* ground glass */}
    <rect x={70} y={320} width={130} height={180} rx={8} fill={GLASS} stroke={C.navy} strokeWidth={6} />
    <rect x={240} y={330} width={110} height={170} rx={6} fill={C.navy} />
    <circle cx={330} cy={418} r={7} fill={C.orange} />
    {/* marks */}
    <g opacity={p}>
      <circle cx={135} cy={410} r={40} fill={C.orange} />
      <path d="M115 412 l14 14 l28 -30" fill="none" stroke={C.white} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
    </g>
    <g opacity={warn} transform="translate(300 60)">
      <path d="M0 -46 L50 40 H-50 Z" fill={C.orange} stroke={C.white} strokeWidth={6} strokeLinejoin="round" />
      <rect x={-5} y={-18} width={10} height={34} rx={5} fill={C.white} />
      <circle cx={0} cy={28} r={6} fill={C.white} />
    </g>
  </svg>
);

/**
 * Kitchen: tiled wall, counter, a deck mixer with a tall spout over the sink, and the cabinet under it.
 * `drip` 0..1 shows drops from the spout; `open` 0..1 opens the cabinet doors on the pipes;
 * `leak` 0..1 shows a visible drip at a joint under the sink and a small puddle; `mark` circles it;
 * `fixed` 0..1 brings a spanner in and stops the joint drip. `t` drives the loops.
 */
export const KitchenSink: React.FC<{t: number; drip?: number; open?: number; leak?: number; mark?: number; fixed?: number; width?: number; steam?: number}> = ({
  t,
  drip = 0,
  open = 0,
  leak = 0,
  mark = 0,
  fixed = 0,
  width = 860,
  steam = 0,
}) => {
  const cyc = (period: number, off = 0) => ((t + off) % period) / period;
  const d1 = cyc(26);
  const d2 = cyc(34, 9);
  const lk = leak * (1 - fixed);
  const sx = 1 - 0.78 * open; // door scale
  return (
    <svg width={width} height={width} viewBox="0 0 900 900" style={{overflow: 'hidden', borderRadius: 44, flex: 'none'}}>
      {/* wall tiles */}
      <rect width={900} height={500} fill="#E7EDF3" />
      <g stroke="#D3DCE6" strokeWidth={4}>
        {[100, 200, 300, 400].map((y) => (
          <line key={y} x1={0} y1={y} x2={900} y2={y} />
        ))}
        {[150, 300, 450, 600, 750].map((x) => (
          <line key={x} x1={x} y1={0} x2={x} y2={500} />
        ))}
      </g>
      {/* steam from a pot on the right (busy kitchen) */}
      <g opacity={steam}>
        <rect x={720} y={380} width={140} height={90} rx={18} fill={C.navy} />
        <rect x={706} y={370} width={168} height={18} rx={9} fill={C.soft} />
        {[0, 1, 2].map((k) => (
          <path
            key={k}
            d={`M${750 + k * 40} 350 q-20 -40 0 -80 q20 -40 0 -80`}
            fill="none"
            stroke={C.white}
            strokeWidth={10}
            strokeLinecap="round"
            strokeDasharray="30 26"
            strokeDashoffset={-(t * 2 + k * 18)}
            opacity={0.7}
          />
        ))}
      </g>
      {/* counter */}
      <rect x={0} y={470} width={900} height={44} fill="#DDE5EE" />
      <rect x={0} y={514} width={900} height={18} fill={C.soft} />
      <rect x={250} y={476} width={380} height={22} rx={8} fill={C.deep} />
      {/* mixer */}
      <rect x={520} y={430} width={80} height={46} rx={14} fill={C.white} stroke="#C9D4DF" strokeWidth={3} />
      <rect x={545} y={240} width={30} height={200} rx={15} fill={C.white} />
      <path d="M560 250 Q560 150 470 150 Q400 150 400 230 V300" fill="none" stroke={C.white} strokeWidth={30} strokeLinecap="round" />
      <rect x={384} y={296} width={32} height={22} rx={8} fill="#C9D4DF" />
      <g transform="rotate(-20 580 300)">
        <rect x={578} y={286} width={96} height={24} rx={12} fill={C.orange} />
      </g>
      {/* spout drips */}
      {drip > 0
        ? [d1, d2].map((ph, i) => (
            <path
              key={i}
              transform={`translate(400 ${322 + ph * 160}) scale(0.8)`}
              d="M0 -26 C8 -12 16 -2 16 8 A16 16 0 0 1 -16 8 C-16 -2 -8 -12 0 -26 Z"
              fill="#8FB4D9"
              opacity={drip * (ph < 0.9 ? 1 : (1 - ph) * 10)}
            />
          ))
        : null}
      {/* cabinet interior */}
      <rect x={110} y={532} width={680} height={368} fill={C.deep} />
      {/* pipes under the sink */}
      <g opacity={open}>
        <path d="M440 532 V640 Q440 700 500 700 Q560 700 560 640 V620 H790" fill="none" stroke="#C9D4DF" strokeWidth={30} strokeLinejoin="round" />
        <rect x={420} y={600} width={40} height={26} rx={6} fill="#9FB0C2" />
        {/* angle valves and hoses */}
        <path d="M220 700 Q260 640 300 532" fill="none" stroke="#8496AA" strokeWidth={14} />
        <path d="M680 760 Q640 640 600 532" fill="none" stroke="#8496AA" strokeWidth={14} />
        <rect x={196} y={690} width={48} height={30} rx={8} fill={C.white} />
        <rect x={210} y={672} width={20} height={22} rx={6} fill={C.orange} />
        <rect x={656} y={750} width={48} height={30} rx={8} fill={C.white} />
        <rect x={670} y={732} width={20} height={22} rx={6} fill={C.orange} />
        {/* visible drip at the joint + puddle */}
        <g opacity={lk}>
          <path
            transform={`translate(440 ${640 + cyc(22) * 200}) scale(0.7)`}
            d="M0 -26 C8 -12 16 -2 16 8 A16 16 0 0 1 -16 8 C-16 -2 -8 -12 0 -26 Z"
            fill="#8FB4D9"
          />
          <ellipse cx={440} cy={872} rx={90} ry={14} fill="#8FB4D9" opacity={0.7} />
        </g>
        <circle cx={440} cy={614} r={70} fill="none" stroke={C.orange} strokeWidth={10} strokeDasharray={440} strokeDashoffset={440 * (1 - mark)} />
        {fixed > 0 ? (
          <g opacity={Math.min(1, fixed * 4)} transform={`rotate(${-20 + 40 * fixed} 440 613)`}>
            <rect x={440} y={601} width={200} height={24} rx={12} fill={C.orange} />
            <path d="M440 579 a34 34 0 1 0 0 68 l0 -20 l16 -14 l-16 -14 z" fill={C.orange} />
          </g>
        ) : null}
      </g>
      {/* doors (hinged on the outer edges) */}
      <g transform={`translate(110 0) scale(${sx} 1) translate(-110 0)`}>
        <rect x={110} y={532} width={340} height={368} fill={C.navy} stroke={C.deep} strokeWidth={6} />
        <rect x={400} y={600} width={14} height={80} rx={7} fill={C.orange} />
      </g>
      <g transform={`translate(790 0) scale(${sx} 1) translate(-790 0)`}>
        <rect x={450} y={532} width={340} height={368} fill={C.navy} stroke={C.deep} strokeWidth={6} />
        <rect x={486} y={600} width={14} height={80} rx={7} fill={C.orange} />
      </g>
    </svg>
  );
};

/**
 * Living-room wall with a sofa. A scuff and scratch on the wall just past the sofa arm; a hairline crack up left.
 * `patch` 0..1 rolls a small trim roller over the scratch only and paints it out in a near-match colour
 * (close, not identical); `crack` 0..1 fills the hairline crack; `ring` circles the scratch. `t` drives the roller.
 */
export const WALL = '#E8E0D4';
export const WALL_NEAR = '#EBE4D9';
export const WallSofa: React.FC<{patch?: number; crack?: number; ring?: number; t?: number; width?: number; uid?: string}> = ({
  patch = 0,
  crack = 0,
  ring = 0,
  t = 0,
  width = 860,
  uid = 'ws',
}) => {
  const cx = 770;
  const cy = 540;
  const ry = 470 + patch * 150; // roller y while painting (top to bottom)
  return (
    <svg width={width} height={width} viewBox="0 0 900 900" style={{overflow: 'hidden', borderRadius: 44, flex: 'none'}}>
      <defs>
        <clipPath id={`${uid}-patch`}>
          <rect x={600} y={0} width={300} height={patch >= 1 ? 900 : ry} />
        </clipPath>
      </defs>
      <rect width={900} height={900} fill={WALL} />
      {/* skirting and floor */}
      <rect x={0} y={760} width={900} height={20} fill="#D2C7B8" />
      <rect x={0} y={780} width={900} height={120} fill="#B9C6D3" />
      {/* a framed picture */}
      <rect x={260} y={150} width={300} height={200} rx={8} fill={C.white} stroke={C.navy} strokeWidth={10} />
      <path d="M290 320 L370 230 L430 290 L470 250 L530 320 Z" fill={C.soft} />
      <circle cx={490} cy={200} r={20} fill={C.orange} />
      {/* hairline crack up left, then filled */}
      <path d="M100 100 l26 40 l-10 34 l30 46 l-8 30 l24 44" fill="none" stroke="#7D7468" strokeWidth={3.5} strokeLinecap="round" strokeLinejoin="round" opacity={1 - crack} />
      <path d="M100 100 l26 40 l-10 34 l30 46 l-8 30 l24 44" fill="none" stroke={WALL_NEAR} strokeWidth={18} strokeLinecap="round" strokeLinejoin="round" opacity={crack} />
      {/* scuff + scratch */}
      <ellipse cx={cx} cy={cy} rx={70} ry={40} fill="#B8AD9E" opacity={0.75} />
      <path
        d={`M${cx - 66} ${cy - 14} L${cx + 62} ${cy - 34} M${cx - 56} ${cy + 12} L${cx + 58} ${cy - 8} M${cx - 34} ${cy + 34} L${cx + 40} ${cy + 20}`}
        stroke="#5F574D"
        strokeWidth={6}
        strokeLinecap="round"
      />
      {/* touch-up: an organic patch in a near-match colour, revealed where the roller has passed */}
      <g clipPath={`url(#${uid}-patch)`} opacity={patch > 0 ? 1 : 0}>
        <path
          d={`M${cx - 96} ${cy - 20} C${cx - 90} ${cy - 76} ${cx + 70} ${cy - 84} ${cx + 96} ${cy - 30} C${cx + 112} ${cy + 20} ${cx + 70} ${cy + 72} ${cx} ${cy + 66} C${cx - 70} ${cy + 64} ${cx - 104} ${cy + 30} ${cx - 96} ${cy - 20} Z`}
          fill={WALL_NEAR}
        />
      </g>
      <circle cx={cx} cy={cy} r={104} fill="none" stroke={C.orange} strokeWidth={10} strokeDasharray={660} strokeDashoffset={660 * (1 - ring)} opacity={ring > 0.02 ? 1 : 0} />
      {/* sofa */}
      <rect x={60} y={520} width={540} height={110} rx={30} fill={C.soft} />
      <rect x={40} y={610} width={580} height={140} rx={30} fill={C.navy} />
      <rect x={20} y={560} width={90} height={190} rx={36} fill={C.navy} />
      <rect x={560} y={560} width={90} height={190} rx={36} fill={C.navy} />
      <rect x={140} y={540} width={130} height={90} rx={24} fill={C.orange} />
      <rect x={400} y={540} width={130} height={90} rx={24} fill={C.white} />
      <rect x={70} y={750} width={30} height={24} rx={6} fill={C.deep} />
      <rect x={570} y={750} width={30} height={24} rx={6} fill={C.deep} />
      {/* trim roller */}
      {patch > 0 && patch < 1 ? (
        <g transform={`translate(${cx + Math.sin(t / 3) * 24} ${ry})`}>
          <rect x={-70} y={-24} width={140} height={48} rx={24} fill={C.white} stroke="#C9D4DF" strokeWidth={4} />
          <path d="M70 0 H96 V80" fill="none" stroke="#8496AA" strokeWidth={10} strokeLinecap="round" />
          <rect x={82} y={80} width={28} height={100} rx={14} fill={C.orange} />
        </g>
      ) : null}
    </svg>
  );
};

/** Two wall close-ups: a hairline crack that gets filled (check), and a wide structural-looking crack that needs assessment (!). */
export const CrackPair: React.FC<{size?: number; fill?: number; warn?: number}> = ({size = 380, fill = 0, warn = 1}) => (
  <div style={{display: 'flex', gap: 30, justifyContent: 'center'}}>
    <svg width={size} height={size} viewBox="0 0 380 380" style={{flex: 'none'}}>
      <rect width={380} height={380} rx={32} fill={WALL} />
      <path d="M90 40 l30 60 l-14 50 l40 70 l-10 50 l30 80" fill="none" stroke="#7D7468" strokeWidth={4} strokeLinecap="round" opacity={1 - fill} />
      <path d="M90 40 l30 60 l-14 50 l40 70 l-10 50 l30 80" fill="none" stroke={WALL_NEAR} strokeWidth={22} strokeLinecap="round" opacity={fill} />
      <g opacity={fill}>
        <circle cx={300} cy={80} r={44} fill={C.orange} />
        <path d="M280 82 l14 14 l26 -30" fill="none" stroke={C.white} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
      </g>
    </svg>
    <svg width={size} height={size} viewBox="0 0 380 380" style={{flex: 'none'}}>
      <rect width={380} height={380} rx={32} fill={WALL} />
      <path d="M60 20 L110 110 L80 170 L160 250 L130 300 L190 370 L215 370 L160 300 L195 250 L118 170 L145 110 L92 20 Z" fill="#6B6155" />
      <g opacity={warn} transform="translate(300 84)">
        <path d="M0 -48 L52 42 H-52 Z" fill={C.orange} stroke={C.white} strokeWidth={6} strokeLinejoin="round" />
        <rect x={-5} y={-20} width={10} height={36} rx={5} fill={C.white} />
        <circle cx={0} cy={30} r={6} fill={C.white} />
      </g>
    </svg>
  </div>
);

/** A wall-colour chip and the touch-up chip beside it: close, not identical. */
export const ColorChips: React.FC<{size?: number; p?: number}> = ({size = 300, p = 1}) => (
  <svg width={size * 2 + 40} height={size} viewBox={`0 0 ${size * 2 + 40} ${size}`} style={{flex: 'none'}}>
    <rect x={size + 40} y={0} width={size} height={size} rx={36} fill={WALL} />
    <rect x={0} y={0} width={size} height={size} rx={36} fill={WALL_NEAR} opacity={p} />
    <rect x={size + 40} y={0} width={size} height={size} rx={36} fill="none" stroke={C.white} strokeWidth={10} />
    <rect x={0} y={0} width={size} height={size} rx={36} fill="none" stroke={C.white} strokeWidth={10} opacity={p} />
  </svg>
);
