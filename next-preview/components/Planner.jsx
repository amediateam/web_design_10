'use client';
import {useState} from 'react';
// Inferred local UI, not original state machine.
const modes=['Trip','Guide','Event'];
export default function Planner(){const [mode,setMode]=useState(modes[0]);return <section id="features"><h2>Planning options</h2><div className="tabs">{modes.map(m=><button key={m} onClick={()=>setMode(m)} aria-pressed={m===mode}>{m}</button>)}</div><p role="status">{mode} preview — original service not connected.</p></section>}