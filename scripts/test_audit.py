import unittest, json
from audit import safe_url, map_summary, Links
class Tests(unittest.TestCase):
    def test_scope(self):
        self.assertEqual(safe_url('https://www.gaidly.com/','/x.js'),'https://www.gaidly.com/x.js')
        for url in ['https://example.org/x','http://www.gaidly.com/x','/x?token=1','https://www.gaidly.com@elsewhere.test/x']:
            self.assertIsNone(safe_url('https://www.gaidly.com/',url))
    def test_map(self):
        self.assertEqual(map_summary(json.dumps({'version':3,'sources':['x'],'mappings':'','sourcesContent':['a']}).encode()),{'valid':True,'sources':1,'embedded':1})
        self.assertFalse(map_summary(b'<html>').get('valid'))
    def test_links(self):
        p=Links();p.feed('<script src="/x.js"></script><link rel="modulepreload" href="/a.js"><a href="/blog">Blog</a>')
        self.assertEqual(p.assets,['/x.js','/a.js']);self.assertEqual(p.routes,['/blog'])
if __name__=='__main__':unittest.main()
