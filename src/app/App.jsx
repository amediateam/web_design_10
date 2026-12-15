// TODO: inferred from build — original router not available; provisional independent routing.
import {lazy,Suspense} from 'react';
import {Routes,Route} from 'react-router-dom';
import {Header,Footer} from '../components/layout/SiteChrome.jsx';
const Home=lazy(()=>import('../pages/Home.jsx'));
const ReferencePage=lazy(()=>import('../pages/ReferencePage.jsx'));
export default function App(){return <><Header/><main id="main"><Suspense fallback={<p role="status">Loading…</p>}><Routes><Route path="/" element={<Home/>}/>{['/about','/blog','/help','/terms','/privacy','/eula','/blog/:slug','/articles/:slug'].map(path=><Route key={path} path={path} element={<ReferencePage/>}/>)}<Route path="*" element={<ReferencePage missing/>}/></Routes></Suspense></main><Footer/></>}