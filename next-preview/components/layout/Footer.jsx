import Link from 'next/link';
import {routes} from '../../lib/routes';
import Signup from '../Signup';
import CookieNotice from './CookieNotice';
export default function Footer(){return <footer className="site-footer"><div className="footer-grid"><div><strong className="brand">Travel preview</strong><p>Independent reconstruction. Sample content only.</p><nav aria-label="Footer">{routes.map(r=><Link key={r.path} href={r.path}>{r.label}</Link>)}</nav></div><div><h2>Newsletter</h2><Signup kind="newsletter"/></div></div><CookieNotice/><small>No original services are connected.</small></footer>}
