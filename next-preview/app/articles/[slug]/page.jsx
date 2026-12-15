import {notFound} from 'next/navigation';
import {articles} from '../../../lib/routes';
import ReferencePage from '../../../components/ReferencePage';
export const dynamicParams=false;
export function generateStaticParams(){return articles.filter(a=>a.path.startsWith('/articles/')).map(a=>({slug:a.path.split('/').pop()}))}
export default async function Page({params}){const {slug}=await params;const a=articles.find(a=>a.path==='/articles/'+slug);if(!a)notFound();return <ReferencePage path={a.path} title={a.label}/>}