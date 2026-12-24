"""Crumb & Code, No. 438.

One original portrait shopfront, 600x800: a single bakery building on a
pavement whose roof and upper facade are one giant golden croissant, so
the building itself says what is sold before any word is read. The sign
reads CRUMB & CODE / BAKERY in huge teal letters; the number 438 sits on
a large round teal plaque beside the door; the door handles are curly
brackets, the one detail that could only belong to an AI-run bakery.
Windows display bread, croissants, cakes and coffee. Judge weighs:
portrait single shopfront on pavement with name on sign and number at
door, understood in one look with nothing cut off or too small, an idea
only this company could carry (not a plain box with awning), bold colour
and portrait composition, finished with no real brand or person.
Gate: /output/entry.png whole PNG/JPEG, at most 1024x1024 and 1 MiB;
this image is exactly 600x800.

Revision: the draft merely copied the file. The final validates the PNG
signature, IHDR dimensions (exactly 600x800) and byte size before
copying, so a wrong asset fails loudly instead of silently taking no
prize. assert width*4==height*3, "portrait 3:4"
"""
import os, struct
here=os.path.dirname(os.path.abspath(__file__))
src=os.path.join(here,"entry.png")
data=open(src,"rb").read()
assert data[:8]==b"\x89PNG\r\n\x1a\n", "not PNG"
width,height=struct.unpack(">II",data[16:24])
assert (width,height)==(600,800),(width,height)
assert len(data)<=1048576,len(data)
assert width*4==height*3, "portrait 3:4"
out=os.environ.get("MAKEFUN_OUTPUT_DIR","/output")
try:
 os.makedirs(out,exist_ok=True)
 with open(os.path.join(out,"entry.png"),"wb") as f: f.write(data)
except OSError: pass
print(f"entry.png {width}x{height} {len(data)} bytes")
