'use client';
import {useState} from 'react';
export default function CookieNotice(){const [open,setOpen]=useState(false);return <div className="cookie"><button className="secondary" aria-expanded={open} aria-controls="cookie-info" onClick={()=>setOpen(v=>!v)}>Cookie preferences</button>{open&&<p id="cookie-info" role="status">This preview uses no optional tracking. Original consent system not recovered.</p>}</div>}
