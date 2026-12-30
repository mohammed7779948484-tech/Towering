import React from 'react';
import {C} from '../lib/brand';
import {Door} from './Props';

/**
 * Props.tsx's Door with a shake and orange impact marks by the handle (the "push" that finally shuts it).
 * `hit` 0..1 shows the marks, `shake` is a px offset.
 */
export const PushedDoor: React.FC<{close: number; hit?: number; shake?: number; width?: number}> = ({close, hit = 0, shake = 0, width = 360}) => {
  const h = (width * 640) / 360;
  return (
    <div style={{position: 'relative', width, height: h, translate: `${shake}px 0px`}}>
      <Door close={close} width={width} />
      <svg width={width} height={h} viewBox="0 0 360 640" style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <g opacity={hit} stroke={C.orange} strokeWidth={10} strokeLinecap="round">
          <path d="M-20 300 L-70 270" />
          <path d="M-26 330 L-90 330" />
          <path d="M-20 360 L-70 390" />
        </g>
      </svg>
    </div>
  );
};

const Screw: React.FC<{x: number; y: number; turn?: number; out?: number}> = ({x, y, turn = 0, out = 0}) => (
  <g transform={`translate(${x + out * 22} ${y - out * 14})`}>
    {out > 0 ? (
      <>
        <ellipse cx={-out * 22} cy={out * 14} rx={14} ry={14} fill="#0A1E34" opacity={0.5 * out} />
        <path d={`M0 0 L${-out * 22} ${out * 14}`} stroke="#8496AA" strokeWidth={10} strokeLinecap="round" opacity={out} />
      </>
    ) : null}
    <circle r={13} fill="#C9D4DF" stroke={C.navy} strokeWidth={3} />
    <rect x={-9} y={-2.5} width={18} height={5} rx={2} fill={C.navy} transform={`rotate(${turn})`} />
    <rect x={-2.5} y={-9} width={5} height={18} rx={2} fill={C.navy} transform={`rotate(${turn})`} />
  </g>
);

/**
 * Close-up of a door hinge on its frame. `loose` 0..1: top screw backs out and the door leaf sags.
 * `tighten` 0..1: a screwdriver comes in and turns the screw home (loose effect goes back to 0).
 */
export const HingeClose: React.FC<{loose?: number; tighten?: number; t?: number; width?: number}> = ({loose = 1, tighten = 0, t = 0, width = 320}) => {
  const l = loose * (1 - tighten);
  const sag = l * (4 + Math.sin(t / 5) * 2);
  const turn = tighten * 540;
  return (
    <svg width={width} height={width} viewBox="0 0 320 320" style={{flex: 'none', overflow: 'visible'}}>
      <rect width={320} height={320} rx={36} fill={C.mist} />
      {/* frame (right) and leaf edge (left) */}
      <rect x={176} y={0} width={110} height={320} fill="#B9C7D6" />
      <g transform={`rotate(${sag} 170 40)`}>
        <rect x={24} y={0} width={146} height={320} fill={C.white} stroke="#D3DCE6" strokeWidth={4} />
        <rect x={92} y={60} width={74} height={200} rx={8} fill={C.navy} />
        <Screw x={128} y={95} turn={turn} out={l} />
        <Screw x={128} y={160} />
        <Screw x={128} y={225} />
      </g>
      <rect x={174} y={60} width={74} height={200} rx={8} fill={C.soft} />
      <rect x={160} y={52} width={28} height={216} rx={13} fill={C.orange} />
      <Screw x={212} y={95} />
      <Screw x={212} y={160} />
      <Screw x={212} y={225} />
      {/* screwdriver */}
      <g opacity={Math.min(1, tighten * 6, (1 - tighten) * 6 + 0.001)} transform={`translate(${-150 + 150 * Math.min(1, tighten * 4)} 0)`}>
        <rect x={-60} y={85} width={150} height={20} rx={10} fill="#8496AA" transform="rotate(-12 120 95)" />
        <rect x={-150} y={72} width={110} height={46} rx={20} fill={C.orange} transform="rotate(-12 120 95)" />
      </g>
    </svg>
  );
};

/**
 * Close-up of the latch tongue on the door edge and the strike plate on the frame.
 * `misalign` 0..1 drops the tongue below the strike hole; 0 means it lines up and slides in.
 */
export const LatchClose: React.FC<{misalign?: number; width?: number}> = ({misalign = 1, width = 320}) => {
  const dy = misalign * 64;
  const inHole = 1 - misalign;
  return (
    <svg width={width} height={width} viewBox="0 0 320 320" style={{flex: 'none', overflow: 'visible'}}>
      <rect width={320} height={320} rx={36} fill={C.mist} />
      <rect x={190} y={0} width={100} height={320} fill="#B9C7D6" />
      <rect x={196} y={96} width={62} height={128} rx={10} fill="#E3E9EF" stroke={C.navy} strokeWidth={4} />
      <rect x={212} y={142} width={30} height={36} rx={6} fill={C.navy} />
      <rect x={24} y={0} width={150} height={320} fill={C.white} stroke="#D3DCE6" strokeWidth={4} />
      <rect x={140} y={100} width={30} height={120} rx={6} fill="#C9D4DF" />
      <path
        d={`M150 ${144 + dy} h${30 + inHole * 34} q16 0 16 16 v4 q0 16 -16 16 h-${30 + inHole * 34} z`}
        fill={C.orange}
      />
      {misalign > 0.3 ? (
        <path d={`M262 ${162} v${dy + 8}`} stroke={C.orange} strokeWidth={6} strokeDasharray="8 8" strokeLinecap="round" opacity={misalign} />
      ) : null}
    </svg>
  );
};
