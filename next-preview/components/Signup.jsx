'use client';
import {useState} from 'react';
export default function Signup({kind}){const [status,setStatus]=useState('');const creator=kind==='creator';return <form data-kind={kind} onSubmit={e=>{e.preventDefault();setStatus('Preview only. Nothing was submitted.')}}>{creator&&<label>Name<input name="name" required autoComplete="name"/></label>}<label>Email<input name="email" type="email" required autoComplete="email"/></label><button type="submit">{creator?'Join waitlist':'Subscribe'}</button><p role="status">{status}</p></form>}
