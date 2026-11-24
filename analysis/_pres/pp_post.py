# Reorders the 19 built slides into the 16 slide running order and drops the three removed slides.
import sys
from pptx import Presentation
RAW = r'C:\Projects\Sales_Platform\analysis\_pres\pp_raw.pptx'
OUT = sys.argv[1]
ORDER = [1, 12, 5, 3, 4, 6, 7, 8, 20, 21, 13, 14, 15, 17, 22, 18, 2, 19]   # original positions, in running order
DROP = [9, 10, 16]
prs = Presentation(RAW)
lst = prs.slides._sldIdLst
ids = list(lst)
assert len(ids) == 22, len(ids)
for i in DROP:
    prs.part.drop_rel(ids[i - 1].rId)
for e in ids: lst.remove(e)
for i in ORDER: lst.append(ids[i - 1])
prs.save(OUT)
print('saved', OUT, len(prs.slides._sldIdLst), 'slides')
