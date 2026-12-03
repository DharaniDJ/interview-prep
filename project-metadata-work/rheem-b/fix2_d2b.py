import sys
P = "/Users/nvchinta/.kiro/crew/workspace/interview-prep/project-metadata/rheem/02-e2e-test-framework.md"
s = open(P).read()
def rep(old, new):
    global s
    c = s.count(old)
    if c != 1:
        print("FAIL(%d): %s" % (c, old[:80])); sys.exit(1)
    s = s.replace(old, new)
rep("Limits of each figure: the 70% is a cut",
"What the time saving buys: at the old speed of about 12 hours a test, 175 tests would take 175 x 12 = 2,100 hours, against about 525 hours at about 3 hours each (about 1,575 hours saved). At 12 hours a test, the about 495 available hours would give only 495 / 12 = about 41 tests. This is why few tests were written before.\n\nLimits of each figure: the 70% is a cut")
rep("The real counts of phones, benches and the time per test are not recorded in any source.",
"The real counts of phones and benches are not recorded in any source.")
rep('The situation description says "about 2 or 3 in every 100"', 'Another description of the same period gives about 2 to 3 in every 100')
rep('The spoken answers say "about 3 a morning" and "about one a night" for the same tests', 'Other wording gives about 3 a morning and about one a night for the same tests')
rep("the split by trigger is not recorded |", "the split by trigger is derived in section 12 |")
rep("The shorter interview-safe version of the story names only lab test heaters and tells no simulator story", "A shorter description of the same work gives lab test heaters only")
rep('The shorter interview-safe version says "a few" every morning', 'A shorter description says "a few" every morning')
open(P, "w").write(s)
