import Section from '../shared/Section';
import TravelCard from '../shared/TravelCard';
export default function CreatorShowcase(){return <Section id="creator-showcase" title="Ideas from travel creators"><div className="card-grid">{['Local discoveries','Weekend itineraries','Hidden gems'].map((x,i)=><TravelCard key={x} title={x} subtitle="Illustrative creator card" tone={i}/>)}</div></Section>}
