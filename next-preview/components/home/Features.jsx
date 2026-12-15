'use client';
import {useState} from 'react';
import Section from '../shared/Section';
import {features} from '../../lib/fixtures';
export default function Features(){const [i,setI]=useState(0);return <Section id="features" title="Travel tools in one place"><div className="tabs" aria-label="Feature selector">{features.map(([t],n)=><button key={t} aria-pressed={n===i} onClick={()=>setI(n)}>{t}</button>)}</div><div className="panel" aria-live="polite"><h3>{features[i][0]}</h3><p>{features[i][1]}</p></div></Section>}
