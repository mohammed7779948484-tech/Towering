"""Cover: the host, the only handle in the house, and the title. Nothing that gives the advertiser away."""
from draw import *; import scenes
_spk=scenes.spk; scenes.spk=lambda *a,**k:None
s=surface(); c=s.getCanvas(); c.clear(C(MINT)); c.save(); scenes.s1(c,K.s2-.05); c.restore()
L('دليل سلامة',150).draw(c,935,262,fill(NAVY),dot=fill(ORANGE)); L('البيت',214).draw(c,935,448,fill(NAVY),dot=fill(ORANGE))
badge(c,196,372,'١',78)
light(c); grain(c,3); save(s,os.path.join(ROOT,'out','الغلاف.png'))
