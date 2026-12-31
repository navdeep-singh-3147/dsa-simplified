"""What the sidebar shows. Each language has its own tree, so a new one can bring its own pages.
To add a language: write src/<id>/, add its tree to NAVS, and set ready to True in LANGS.
Use the same page ids in every language: the switcher then stays on the page that is open."""
LANGS=[dict(id='python',name='Python',ab='Py',ready=True),dict(id='java',name='Java',ab='Ja',ready=False),dict(id='cpp',name='C++',ab='C+',ready=False),dict(id='javascript',name='JavaScript',ab='JS',ready=False)]
# in learning order: each topic uses only what came before it
NEXT=['Strings','Linked lists','Stacks and queues','Trees','Heaps','Tries','Graphs','Backtracking','Dynamic programming','Design a data structure']
NAVS={'python':{
 'pins':[['intro','Introduction','home'],['problems','Problems','code'],['mock','Mock interview','chat']],
 'sections':[
  {'t':'First steps','p':[['how-to-solve','Solve a problem in 35 minutes'],['complexity','Big O in simple words'],['ds-map','All data structures at a glance'],['recursion','Recursion, step by step']]},
  {'t':'Data structures and algorithms','topics':[
    {'t':'Arrays','g':[
      ['Basics',[['array-basics','How Python lists work'],['array-tricks','Python tricks for arrays'],['sorting','Sorting algorithms'],['pattern-map','Which pattern do I use?']]],
      ['Patterns',[['hash-lookup','Hash map lookup'],['two-pointers','Two pointers'],['sliding-window','Sliding window'],['prefix-sums','Prefix sums'],['kadane','Running best (Kadane)'],['sort-first','Sort first'],['intervals','Intervals'],['in-place','In-place tricks'],['matrix','Matrix problems']]],
      ['Revise',[['drills','Code drills'],['cheat-sheet','All tricks on one page']]]]},
    {'t':'Binary search','g':[
      ['Basics',[['binary-search','The idea and two templates']]],
      ['Patterns',[['search-rotated','Rotated lists and peaks'],['search-answer','Search the answer']]]]}],
   'next':NEXT},
  {'t':'AI and ML coding','p':[['numpy','NumPy arrays'],['practical','Build small AI tools']]}]}}
def pages(lang):
    """[(id, title, where)] in reading order."""
    n=NAVS[lang];pin={p[0]:p for p in n['pins']};o=[('intro',pin['intro'][1],'')]
    for s in n['sections']:
        o+=[(i,t,s['t']) for i,t in s.get('p',[])]
        for tp in s.get('topics',[]):o+=[(i,t,f"{tp['t']} / {g}") for g,ps in tp['g'] for i,t in ps]
    return o+[(i,p[1],'') for i,p in pin.items() if i!='intro']
