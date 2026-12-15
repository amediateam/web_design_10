import Section from '../shared/Section';
export default function PressStrip(){return <Section id="press" title="Travel stories in the spotlight"><p>Original publication logos are not included.</p><div className="press-strip" aria-label="Illustrative publication placeholders">{['Travel','Culture','Design','Explore'].map(x=><span key={x}>{x}</span>)}</div></Section>}
