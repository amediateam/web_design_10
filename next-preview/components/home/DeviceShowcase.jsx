import Section from '../shared/Section';
import TravelCard from '../shared/TravelCard';
import Reveal from '../shared/Reveal';
export default function DeviceShowcase(){return <Section id="devices" title="A travel companion in your pocket"><Reveal><div className="device-grid">{['Discover','Your plan','Saved ideas'].map((t,i)=><div className="phone" key={t}><div className="phone-notch" aria-hidden="true"/><h3>{t}</h3><TravelCard title="Sample destination" subtitle="Illustrative interface" tone={i}/></div>)}</div></Reveal><p>Original Canvas and video implementations remain unrecovered.</p></Section>}
