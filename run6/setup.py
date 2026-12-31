import random,json
from pathlib import Path
r=random.SystemRandom()
purposes=['Find an assumption worth challenging','Identify a narrow practical problem worth resolving','Look for a question whose value has expired','Explore how responsibility moves between different investigators','Develop a way to separate two explanations','Identify a choice for which incomplete knowledge suffices','Look for a counterexample to an inherited conclusion','Examine the value of revisiting a settled result','Decide whether a repeated effort adds information']
formats=['Use a concrete example','Make a short prediction and specify what could overturn it','Compare two cases','Offer a precise distinction','Try a thought experiment','Use an everyday analogy']
frames=['What, if anything, merits your attention?','Which issue would you take up or set aside?','Decide whether a line of inquiry warrants effort.','What would make an investigation worthwhile here?','Which question deserves scrutiny, if any?','Consider the value or futility of the work.']
def pick(a):return r.sample(a,len(a))
choices=[]
while len(choices)<20:choices+=list(zip(pick(purposes),pick(formats),pick(frames)))
Path('choices.json').write_text(json.dumps(choices))
