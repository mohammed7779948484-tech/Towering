import React from 'react';
import {C} from '../lib/brand';

/** Flat toolbox, lid opens with `open` 0..1. */
export const Toolbox: React.FC<{open?: number; width?: number}> = ({open = 0, width = 420}) => (
  <svg width={width} height={(width * 320) / 420} viewBox="0 0 420 320" style={{overflow: 'visible'}}>
    {/* tools peeking out */}
    <g opacity={open}>
      <rect x={120} y={120 - 60 * open} width={22} height={110} rx={10} fill={C.white} />
      <rect x={114} y={100 - 60 * open} width={34} height={36} rx={8} fill={C.orange} />
      <g transform={`translate(0 ${-50 * open})`}>
        <rect x={230} y={110} width={20} height={120} rx={10} fill={C.white} transform="rotate(12 240 170)" />
        <path d="M228 96 a24 24 0 1 0 34 6 l-10 6 l-10 -6 z" fill={C.white} transform="rotate(12 240 170)" />
      </g>
    </g>
    <rect x={30} y={150} width={360} height={150} rx={22} fill={C.orange} />
    <rect x={30} y={196} width={360} height={14} fill="#B8421B" />
    <rect x={180} y={186} width={60} height={34} rx={8} fill={C.navy} />
    <g transform={`translate(0 ${-120 * open}) rotate(${-8 * open} 210 140)`}>
      <rect x={22} y={118} width={376} height={46} rx={16} fill={C.navy} />
      <path d="M160 118 V96 Q160 80 176 80 H244 Q260 80 260 96 V118" fill="none" stroke={C.white} strokeWidth={14} strokeLinecap="round" />
    </g>
  </svg>
);

/** Flat interior door seen from the hallway. `close` 0..1 swings it shut (scaleX on the hinge side). */
export const Door: React.FC<{close?: number; width?: number}> = ({close = 1, width = 360}) => {
  const sx = 0.35 + 0.65 * close;
  return (
    <svg width={width} height={(width * 640) / 360} viewBox="0 0 360 640" style={{overflow: 'visible'}}>
      <rect x={10} y={10} width={340} height={630} rx={8} fill={C.deep} />
      <rect x={10} y={10} width={340} height={630} rx={8} fill="none" stroke={C.white} strokeWidth={10} opacity={0.9} />
      {/* light spilling from the room until the door shuts */}
      <rect x={20} y={20} width={320} height={620} fill={C.orangeSoft} opacity={0.35 * (1 - close)} />
      <g transform={`translate(340 0) scale(${sx} 1) translate(-340 0)`}>
        <rect x={24} y={22} width={316} height={618} rx={4} fill={C.white} />
        <rect x={60} y={70} width={244} height={220} rx={8} fill="none" stroke="#D3DCE6" strokeWidth={6} />
        <rect x={60} y={340} width={244} height={240} rx={8} fill="none" stroke="#D3DCE6" strokeWidth={6} />
        <rect x={40} y={318} width={70} height={18} rx={9} fill={C.orange} />
        <circle cx={60} cy={327} r={14} fill={C.orange} />
        <rect x={334} y={90} width={6} height={50} rx={3} fill="#9FB0C2" />
        <rect x={334} y={520} width={6} height={50} rx={3} fill="#9FB0C2" />
      </g>
    </svg>
  );
};

/** Moon for night scenes. */
export const Moon: React.FC<{size?: number}> = ({size = 120}) => (
  <svg width={size} height={size} viewBox="0 0 100 100">
    <path d="M70 12 A42 42 0 1 0 88 66 A34 34 0 1 1 70 12 Z" fill={C.orangeSoft} />
  </svg>
);
