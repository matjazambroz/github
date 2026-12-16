s = open('build_site.py').read()
if 'mobile_extra' not in s:
    s = s.replace("css=re.search(r'<helmet>\\s*<style>(.*?)</style>',src,re.S).group(1)",
                  "css=re.search(r'<helmet>\\s*<style>(.*?)</style>',src,re.S).group(1)+open('mobile_extra.css').read()")
    s = s.replace("root=re.sub(r'(<div class=\"rt\"[^>]*>)',lambda m:m[1]+menu,root,1)",
        "root=re.sub(r'(<div class=\"rt\"[^>]*>)',lambda m:m[1]+menu,root,1)\n"
        "root,n1=re.subn(r'<div style=\"([^\"]*)\">(<div role=\"tablist\")',r'<div class=\"zw\" style=\"\\1\">\\2',root)\n"
        "root,n2=re.subn(r'(<section id=\"zgodbe\"[^>]*>)<div style=',r'\\1<div class=\"zp\" style=',root)\n"
        "root,n3=re.subn(r'<div style=\"(flex: none; width: 200px; height: 200px;)',r'<div class=\"lc\" style=\"\\1',root)\n"
        "print('classes',n1,n2,n3)")
    s = s.replace("<script>%s</script>\n<script defer", "<script>%s</script>\n<script>'''+open('mobile_extra.js').read()+'''</script>\n<script defer")
open('build_site.py', 'w').write(s)
