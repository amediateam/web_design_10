'use client';
import {useState} from 'react';
import Section from '../shared/Section';
import TravelCard from '../shared/TravelCard';
import {destinations} from '../../lib/fixtures';
export default function DestinationExplorer(){const [region,setRegion]=useState('All');return <Section id="destinations" title="Explore the world"><div className="tabs" aria-label="Region filter">{['All',...destinations.map(d=>d[0])].map(r=><button key={r} onClick={()=>setRegion(r)} aria-pressed={r===region}>{r}</button>)}</div><div className="card-grid" data-testid="destination-grid">{destinations.map(([r,t],i)=>({r,t,i})).filter(d=>region==='All'||d.r===region).map(({r,t,i})=><TravelCard key={r} title={t} subtitle={r} tone={i%3}/>)}</div></Section>}
