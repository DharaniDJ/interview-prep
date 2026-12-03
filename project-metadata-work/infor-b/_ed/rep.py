import sys
P='/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/infor/02-lfso-defects.md'
def apply(pairs):
    t=open(P).read()
    for o,n in pairs:
        c=t.count(o)
        if c!=1:
            print("COUNT",c,"for:",o[:80]); continue
        t=t.replace(o,n)
    open(P,'w').write(t)
