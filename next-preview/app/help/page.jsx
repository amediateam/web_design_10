import Section from '../../components/shared/Section';
import Directory from '../../components/shared/Directory';
import {articles} from '../../lib/routes';
export default function Page(){return <><section className="section"><h1>How can we help?</h1><p>Local help directory; original support service not connected.</p></section><Section id="help-directory" title="Help articles"><Directory label="Search help" entries={articles.filter(a=>a.path.startsWith('/articles/'))}/></Section><Section id="help-contact" title="More support"><a href="https://www.gaidly.com/help">Original help center</a></Section></>}
