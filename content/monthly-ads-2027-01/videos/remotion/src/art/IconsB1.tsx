import React from 'react';
import {C} from '../lib/brand';

// Extra flat icons for days 11, 15, 17, 20 (80x80 grid, same style as Icons.tsx).
type P = {size?: number; color?: string; accent?: string};

const Frame: React.FC<{size: number; children: React.ReactNode}> = ({size, children}) => (
  <svg width={size} height={size} viewBox="0 0 80 80" style={{flex: 'none'}}>
    {children}
  </svg>
);

export const IconFilter: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={10} y={18} width={60} height={44} rx={7} fill="none" stroke={color} strokeWidth={6} />
    <path d="M24 20 V60 M40 20 V60 M56 20 V60 M12 33 H68 M12 47 H68" stroke={color} strokeWidth={3} opacity={0.5} />
    <path d="M54 6 l4 8 l8 4 l-8 4 l-4 8 l-4 -8 l-8 -4 l8 -4 z" fill={accent} />
  </Frame>
);

export const IconIndoor: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={6} y={18} width={68} height={30} rx={9} fill={color} />
    <rect x={14} y={38} width={52} height={5} rx={2.5} fill={C.white} opacity={0.7} />
    <path d="M22 56 C25 61 27 63 27 66 A5 5 0 0 1 17 66 C17 63 19 61 22 56 Z M40 56 C43 61 45 63 45 66 A5 5 0 0 1 35 66 C35 63 37 61 40 56 Z M58 56 C61 61 63 63 63 66 A5 5 0 0 1 53 66 C53 63 55 61 58 56 Z" fill={accent} />
  </Frame>
);

export const IconDrain: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={8} y={10} width={44} height={20} rx={7} fill={color} />
    <path d="M44 30 V48 Q44 60 56 60 H72" fill="none" stroke={color} strokeWidth={7} strokeLinecap="round" />
    <path d="M70 66 C73 71 75 73 75 76 A5 5 0 0 1 65 76 C65 73 67 71 70 66 Z" fill={accent} />
  </Frame>
);

export const IconHinge: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={18} y={10} width={20} height={60} rx={4} fill={color} />
    <rect x={42} y={10} width={20} height={60} rx={4} fill={color} opacity={0.7} />
    <rect x={36} y={6} width={8} height={68} rx={4} fill={accent} />
    <circle cx={28} cy={24} r={3.5} fill={C.white} />
    <circle cx={28} cy={56} r={3.5} fill={C.white} />
    <circle cx={52} cy={24} r={3.5} fill={C.white} />
    <circle cx={52} cy={56} r={3.5} fill={C.white} />
  </Frame>
);

export const IconChat: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <path d="M40 10 C22 10 9 22 9 38 c0 6 2 12 6 16 L12 70 l15 -5 c4 2 9 3 13 3 c18 0 31 -12 31 -28 S58 10 40 10 Z" fill={color} />
    <rect x={24} y={30} width={32} height={6} rx={3} fill={C.white} />
    <rect x={24} y={42} width={20} height={6} rx={3} fill={accent} />
  </Frame>
);
