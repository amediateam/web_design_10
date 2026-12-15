import './styles.css';
import Header from '../components/layout/Header';
import Footer from '../components/layout/Footer';
export const metadata={title:'Travel planning — recovery preview',description:'Independent local reconstruction laboratory',robots:{index:false,follow:false}};
export default function Layout({children}){return <html lang="en"><body><a className="skip" href="#main">Skip to content</a><Header/><main id="main">{children}</main><Footer/></body></html>}
