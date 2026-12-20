import os, sys, tempfile, types, unittest
from pathlib import Path
from unittest.mock import patch, Mock
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'source/package-root/usr/lib/enigma2/python/Plugins/Extensions/setupGlass17'))
from warderChannelPicons import install_graph_epg, install

REF='1:0:19:A:2:3:C00000:0:0:0:'
PNG=REF.strip(':').replace(':','_')+'.png'

class Checks(unittest.TestCase):
    def setUp(self):
        tmp=tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root=Path(tmp.name)
        self.base=self.root/'hdg17_files'
        self.folder=self.base/'picon'
        self.folder.mkdir(parents=True)
        self.on=True
        self.custom=None
        class Grid:
            showPicon=True
            def buildGraphEntry(self, service, service_name, events, picon, channel):
                return service, service_name, events, ('native' if picon is None else picon), channel
        self.grid=Grid
        self.arguments=(Grid, lambda:self.on, lambda:str(self.base), lambda ref:ref, lambda ref:'ČT24 HD', lambda name:name, lambda:self.custom)
        self.assertTrue(install_graph_epg(*self.arguments))
        self.events=[('event',)]
    def render(self,picon=None):
        return self.grid().buildGraphEntry(REF,'ČT24',self.events,picon,4)
    def test_internal(self):
        png=self.folder/PNG;png.touch()
        service,title,events,path,channel=self.render()
        self.assertEqual((service,title,path,channel),(REF,'ČT24',str(png),4))
        self.assertIs(events,self.events)
    def test_native_fallback(self):
        self.assertEqual(self.render()[3],'native')
    def test_disabled_picons(self):
        (self.folder/PNG).touch()
        self.grid.showPicon=False
        self.assertEqual(self.render()[3],'native')
    def test_other_skin(self):
        (self.folder/PNG).touch()
        self.on=False
        self.assertEqual(self.render()[3],'native')
    def test_does_not_replace_given_pixmap_path(self):
        (self.folder/PNG).touch()
        self.assertEqual(self.render('/some/known.png')[3],'/some/known.png')
    def test_own_picons(self):
        (self.folder/PNG).touch()
        self.custom=self.root/'own'
        self.custom.mkdir()
        (self.custom/PNG).touch()
        self.assertEqual(self.render()[3],str(self.custom/PNG))
    def test_no_radio_request_on_miss(self):
        m=types.ModuleType('Plugins.Extensions.setupGlass17.warderRadioLive')
        m.request_picon=Mock()
        with patch.dict(sys.modules,{m.__name__:m}):
            self.assertEqual(self.render()[3],'native')
        m.request_picon.assert_not_called()
    def test_idempotent(self):
        fn=self.grid.buildGraphEntry
        self.assertFalse(install_graph_epg(*self.arguments))
        self.assertIs(self.grid.buildGraphEntry,fn)
    def test_non_graph_class_untouched(self):
        self.assertFalse(install_graph_epg(object,*self.arguments[1:]))
    def test_mini_fallback(self):
        m=self.base/'picon_50x30';m.mkdir();(m/PNG).touch()
        self.assertEqual(self.render()[3],str(m/PNG))
    def test_channel_list_unchanged(self):
        target=types.SimpleNamespace(getPiconName=lambda ref:'native')
        self.assertTrue(install(target,*self.arguments[1:6],get_custom=self.arguments[6]))
        (self.folder/PNG).touch()
        self.assertEqual(target.getPiconName(REF),str(self.folder/PNG))

if __name__=='__main__':unittest.main(verbosity=2)
