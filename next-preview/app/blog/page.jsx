import Section from '../../components/shared/Section';
import Directory from '../../components/shared/Directory';
import Signup from '../../components/Signup';
import Link from 'next/link';
import {articles} from '../../lib/routes';
export default function Page(){return <><section className="section"><h1>Travel stories</h1><p>Public article route references.</p></section><Section id="blog-featured" title="Featured article"><Link href="/blog/introducing-events-on-gaidly">Events</Link></Section><Section id="blog-directory" title="All articles"><Directory label="Search articles" entries={articles.filter(a=>a.path.startsWith('/blog/'))}/></Section><Section id="blog-subscribe" title="Get updates"><Signup kind="blog"/></Section></>}
