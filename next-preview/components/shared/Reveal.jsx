'use client';
import {useEffect,useRef,useState} from 'react';
// Independent animation interface. No source timing claim.
export default function Reveal({children}){const ref=useRef(null);const [seen,setSeen]=useState(false);useEffect(()=>{if(matchMedia('(prefers-reduced-motion: reduce)').matches||!('IntersectionObserver' in window)){setSeen(true);return}const observer=new IntersectionObserver(entries=>{if(entries.some(e=>e.isIntersecting)){setSeen(true);observer.disconnect()}},{threshold:0.1});if(ref.current)observer.observe(ref.current);return()=>observer.disconnect()},[]);return <div ref={ref} className="reveal" data-seen={seen}>{children}</div>}
