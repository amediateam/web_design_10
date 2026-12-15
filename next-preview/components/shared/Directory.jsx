'use client';
import {useState} from 'react';
import Link from 'next/link';
export default function Directory({entries,label}){const [q,setQ]=useState('');const matches=entries.filter(a=>a.label.toLowerCase().includes(q.trim().toLowerCase()));return <div><label>{label}<input type="search" value={q} onChange={e=>setQ(e.target.value)}/></label><p role="status">{matches.length} results</p><ul className="directory">{matches.map(a=><li key={a.path}><Link href={a.path}>{a.label}</Link></li>)}</ul></div>}
