import React from 'react';
import {C} from '../lib/brand';

type P = {size?: number; color?: string; accent?: string};

const Frame: React.FC<{size: number; children: React.ReactNode}> = ({size, children}) => (
  <svg width={size} height={size} viewBox="0 0 80 80" style={{flex: 'none'}}>
    {children}
  </svg>
);

export const IconTap: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={38} y={26} width={30} height={16} rx={6} fill={color} />
    <rect x={48} y={12} width={8} height={18} rx={4} fill={accent} />
    <path d="M40 34 H24 Q18 34 18 40 V46" fill="none" stroke={color} strokeWidth={8} strokeLinecap="round" />
    <path d="M18 54 C21 59 23 61 23 64 A5 5 0 0 1 13 64 C13 61 15 59 18 54 Z" fill={accent} />
  </Frame>
);

export const IconCistern: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={44} y={10} width={24} height={30} rx={5} fill={color} />
    <rect x={50} y={6} width={12} height={6} rx={3} fill={accent} />
    <path d="M12 40 H66 V46 Q66 60 50 62 L48 72 H28 L30 62 Q12 58 12 46 Z" fill={color} />
  </Frame>
);

export const IconShattaf: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <path d="M30 22 L52 18 Q58 18 58 24 L56 32 Q54 36 50 36 L36 38 Z" fill={color} />
    <path d="M44 36 Q46 60 64 66" fill="none" stroke={color} strokeWidth={6} strokeLinecap="round" />
    <path d="M26 22 L18 18 M26 28 L16 28 M28 34 L20 38" stroke={accent} strokeWidth={4} strokeLinecap="round" />
  </Frame>
);

export const IconHandle: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={48} y={10} width={16} height={60} rx={6} fill={color} />
    <circle cx={56} cy={30} r={7} fill={C.white} />
    <rect x={14} y={25} width={42} height={10} rx={5} fill={accent} />
    <rect x={53} y={48} width={6} height={12} rx={3} fill={C.white} />
  </Frame>
);

export const IconAC: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={6} y={16} width={68} height={30} rx={9} fill={color} />
    <rect x={14} y={36} width={52} height={5} rx={2.5} fill={C.white} opacity={0.7} />
    <path d="M24 52 q5 6 0 12 M40 52 q5 6 0 12 M56 52 q5 6 0 12" fill="none" stroke={accent} strokeWidth={4} strokeLinecap="round" />
  </Frame>
);

export const IconEye: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <path d="M6 40 Q40 6 74 40 Q40 74 6 40 Z" fill="none" stroke={color} strokeWidth={6} strokeLinejoin="round" />
    <circle cx={40} cy={40} r={12} fill={accent} />
  </Frame>
);

export const IconReport: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={20} y={6} width={40} height={68} rx={9} fill={color} />
    <rect x={26} y={16} width={28} height={20} rx={4} fill={C.white} />
    <path d="M30 32 l6 -8 l5 5 l4 -4 l5 7 z" fill={accent} />
    <rect x={26} y={42} width={28} height={5} rx={2.5} fill={C.white} opacity={0.8} />
    <rect x={26} y={52} width={18} height={5} rx={2.5} fill={C.white} opacity={0.8} />
  </Frame>
);

export const IconWrench: React.FC<P> = ({size = 80, color = C.navy, accent = C.orange}) => (
  <Frame size={size}>
    <rect x={14} y={36} width={46} height={10} rx={5} fill={color} transform="rotate(-40 40 40)" />
    <path d="M52 10 a14 14 0 1 0 18 18 l-8 -2 l-6 -6 z" fill={accent} />
  </Frame>
);
