'use client';
import {useState} from 'react';
import Section from '../shared/Section';
import {modes} from '../../lib/fixtures';
export default function Planner(){const [mode,setMode]=useState('Trip');return <Section id="planner" title="Plan your next adventure"><div className="tabs" aria-label="Planning mode">{modes.map(m=><button key={m} onClick={()=>setMode(m)} aria-pressed={m===mode}>{m}</button>)}</div><div className="panel"><h3>{mode} preview</h3><p role="status">{mode} preview — original service not connected.</p><ol><li>Choose a destination</li><li>Explore ideas</li><li>Organize a sample plan</li></ol></div></Section>}
