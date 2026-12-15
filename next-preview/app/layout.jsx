import Link from 'next/link';
import './styles.css';
import {routes} from '../lib/routes';
export const metadata={title:'Travel planning — recovery preview',description:'Independent local reconstruction laboratory',robots:{index:false,follow:false}};
export default function Layout({children}){return <html lang="en"><body><header><Link href="/">Travel preview</Link><nav aria-label="Main"><Link href="/#features">Features</Link><Link href="/#creators">Creators</Link><Link href="/blog">Blog</Link><Link href="/about">About</Link></nav></header><main>{children}</main><footer><nav aria-label="Footer">{routes.map(r=><Link key={r.path} href={r.path}>{r.label}</Link>)}</nav><p>Independent reconstruction preview. No live services.</p></footer></body></html>}