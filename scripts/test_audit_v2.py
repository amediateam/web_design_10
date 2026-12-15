import unittest
from audit_v2 import normalize,adjacent,inline_refs,js_profile,css_profile,Parser
BASE='https://www.gaidly.com/'
class Tests(unittest.TestCase):
    def test_deploy_query(self):
        u=BASE+'_next/static/chunks/a.js?dpl=dpl_test'
        self.assertEqual(normalize(BASE,u),(u,None))
        self.assertEqual(adjacent(u),BASE+'_next/static/chunks/a.js.map?dpl=dpl_test')
    def test_scope(self):
        for u in ['https://elsewhere.test/a.js','/api?token=x','/_next/static/a.js?token=x','http://www.gaidly.com/a.js']:
            self.assertIsNone(normalize(BASE,u)[0])
    def test_inline(self):
        self.assertEqual(inline_refs(['self.__next_f.push([1,"static/chunks/a.js"])']),['/_next/static/chunks/a.js'])
    def test_parser(self):
        p=Parser();p.feed('<script src="/_next/static/chunks/a.js?dpl=1"></script><script>self.__next_f.push([1,"static/chunks/b.js"])</script><img src="/image.webp">')
        self.assertEqual(len(p.refs),2);self.assertEqual(inline_refs(p.inline_parts),['/_next/static/chunks/b.js'])
    def test_js(self):
        x=js_profile('webpackChunk_N_E.push([[2],{123:function(){requestAnimationFrame(f)},456:(a)=>a}])')
        self.assertIn('webpackChunk_N_E',x['markers']);self.assertEqual(x['webpack_numeric_factory_candidates'],['123','456'])
    def test_css(self):
        x=css_profile(':root{--x:1}@media(max-width:1px){a{transition:all 1s}}@keyframes fade{}')
        self.assertEqual((x['custom_properties'],x['media_queries'],x['keyframes'],x['transition_declarations']),(1,1,1,1))
if __name__=='__main__':unittest.main()
