import sys, runpy, inspect
from PIL import ImageFont
F=["-liga","-calt","-dlig"]
def isMono(font):
    p=str(getattr(font,"path","") or "")
    return "JetBrains" in p or "Mono" in p
for name in ("getlength","getbbox","getmask","getmask2"):
    orig=getattr(ImageFont.FreeTypeFont,name)
    sig=inspect.signature(orig)
    def mk(orig,sig):
        def w(self,*a,**k):
            if isMono(self):
                b=sig.bind(self,*a,**k)
                if b.arguments.get("features") is None:
                    b.arguments["features"]=F
                return orig(*b.args,**b.kwargs)
            if a and isinstance(a[0],str) and "==" in a[0]:
                import re
                a=(re.sub(r"=(?==)","=\u2009",a[0]),)+a[1:]
            return orig(self,*a,**k)
        return w
    setattr(ImageFont.FreeTypeFont,name,mk(orig,sig))
sys.argv=["build.py"]+sys.argv[1:]
runpy.run_path(__file__.replace("run_noliga.py","build.py"), run_name="__main__")
