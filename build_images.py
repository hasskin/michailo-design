#!/usr/bin/env python3
"""Curate + resize portfolio images from ~/Desktop/Michailo into img/<project>/."""
import os, shutil
from PIL import Image

SRC = "/Users/haskin/Desktop/Michailo"
DST = "/Users/haskin/Desktop/WebSites/Michailo-Site/img"

# project -> list of source paths (relative to SRC); first = cover
PROJECTS = {
  "wellness": ["Новая папка (3)/4.jpg","Новая папка (3)/1.jpg","Новая папка (3)/3.jpg",
               "Новая папка (3)/5.jpg","Новая папка (3)/hamam_1.jpg","Новая папка (3)/hamam_2.jpg",
               "Новая папка (3)/sauna_1.jpg","Новая папка (3)/sauna_2.jpg"],
  "hallenbad": ["DILLINGEN SCHWIMMBAD/7.jpg","DILLINGEN SCHWIMMBAD/3.jpg","DILLINGEN SCHWIMMBAD/6.jpg",
                "DILLINGEN SCHWIMMBAD/24.jpg","DILLINGEN SCHWIMMBAD/30.jpg",
                "DILLINGEN SCHWIMMBAD/100.jpg","DILLINGEN SCHWIMMBAD/5a.jpg"],
  "stadtwohnung": ["Finish_02_1/11.jpg","Finish_02_1/12.jpg","Finish_02_1/2.jpg","Finish_02_1/16.jpg",
                   "Finish_02_1/21.jpg","Finish_02_1/25.jpg","Finish_02_1/30.jpg","Finish_02_1/5.jpg",
                   "Finish_02_1/9а.jpg"],
  "monochrom": ["MUCHAMED/2.jpg","MUCHAMED/3.jpg","MUCHAMED/7.jpg","MUCHAMED/8.jpg",
                "MUCHAMED/13.jpg","MUCHAMED/14.jpg"],
  "einfamilienhaus": ["Eskizy/62.jpg","Eskizy/57.jpg","Eskizy/39.jpg","Eskizy/43.jpg",
                      "Eskizy/45.jpg","Eskizy/25.jpg"],
  "kuechen": ["k/k11.jpg","k/k12.jpg","k/k7.jpg","k/k2.jpg","k/k16.jpg"],
  "kinder": ["KZ2/164.jpg","KZ2/170.jpg","KZ2/171.jpg","Finish_02_1/17.jpg","Finish_02_1/18.jpg"],
  "baeder": ["Новая папка/10.jpg","Новая папка/2.jpg","Новая папка/12a.jpg",
             "Новая папка/14.jpg","Новая папка/5.jpg"],
}

MAXW = 1800; COVERW = 1100

def save(im, path, maxw, q=80):
    im = im.convert("RGB")
    if im.width > maxw:
        im = im.resize((maxw, round(im.height*maxw/im.width)), Image.LANCZOS)
    im.save(path, "JPEG", quality=q, optimize=True, progressive=True)
    return im.size

for proj, files in PROJECTS.items():
    d = os.path.join(DST, proj); os.makedirs(d, exist_ok=True)
    for i, rel in enumerate(files, 1):
        src = os.path.join(SRC, rel)
        im = Image.open(src)
        w,h = save(im, os.path.join(d, f"{i:02d}.jpg"), MAXW)
        if i == 1:
            cw,ch = save(Image.open(src), os.path.join(d, "cover.jpg"), COVERW, 78)
        print(f"{proj}/{i:02d}  {w}x{h}  <- {rel}")
print("done")
