import unittest,urllib.error
from monitor import check
class Response:
 status=204
 def __enter__(self): return self
 def __exit__(self,*a): pass
class Opener:
 def __init__(self,code): self.code=code
 def open(self,*a,**kw):
  if self.code==204: return Response()
  raise urllib.error.HTTPError('https://example.com',self.code,'error',{},None)
class Test(unittest.TestCase):
 def test_success(self): self.assertEqual(check('https://example.com',opener=Opener(204))['state'],'healthy')
 def test_protected(self): self.assertEqual(check('https://example.com',opener=Opener(401))['state'],'protected')
 def test_redirect(self): self.assertEqual(check('https://example.com',opener=Opener(302))['state'],'redirect')
 def test_reject_secret(self):
  with self.assertRaises(ValueError): check('https://example.com/?token=x')
