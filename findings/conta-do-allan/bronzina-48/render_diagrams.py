from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,FancyBboxPatch,ConnectionPatch
from matplotlib.font_manager import FontProperties
import matplotlib.font_manager as fm

O=Path(__file__).parent
BG='#F7F3EA'; INK='#172325'; MUT='#516063'; RED='#A63138'; TEAL='#1E7774'; LIGHT='#DCDDD3'; GRAY='#AAB3AF'; WHITE='#FFFFFF'
FONT='DejaVu Sans'
plt.rcParams['font.family']=FONT
plt.rcParams['figure.dpi']=160

def canvas():
    fig=plt.figure(figsize=(12,6.75), facecolor=BG)
    ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,1),ylim=(0,1)); ax.axis('off')
    return fig,ax

def txt(ax,x,y,s,size=15,color=INK,weight='normal',ha='left',va='center',**kw):
    return ax.text(x,y,s,fontsize=size,color=color,fontweight=weight,ha=ha,va=va,**kw)

def rect(ax,x,y,w,h,c,ec=None,lw=0):
    return ax.add_patch(Rectangle((x,y),w,h,facecolor=c,edgecolor=ec or c,linewidth=lw))
def rbox(ax,x,y,w,h,c,ec=None):
    return ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.012,rounding_size=0.012',facecolor=c,edgecolor=ec or c,linewidth=1.2))
def line(ax,x1,y1,x2,y2,c=MUT,lw=1.5):
    ax.plot([x1,x2],[y1,y2],color=c,lw=lw,solid_capstyle='round')
def header(ax,kicker,title,sub):
    rect(ax,0,.984,1,.016,RED)
    txt(ax,.055,.943,kicker,11,RED,'bold')
    txt(ax,.055,.861,title,31,INK,'bold')
    txt(ax,.055,.797,sub,14,MUT)
    line(ax,.055,.757,.945,.757,LIGHT,1)
def footer(ax,source,limit):
    line(ax,.055,.12,.945,.12,LIGHT,1)
    txt(ax,.055,.085,limit,12,INK,'bold')
    txt(ax,.055,.04,source,9,MUT)
def save(fig,name):
    fig.savefig(O/name,dpi=160,facecolor=BG)
    plt.close(fig)

# Card 1: three post matrix
fig,ax=canvas()
header(ax,'BRONZINA ARCHIVE  /  OWNERSHIP-SENSITIVE SYMMETRY','Three posts. One publisher.','January 13, 2025 (UTC)  •  All three bylines: revistatimeline.tv')
xs=[.43,.63,.83]
codes=['DExZXtfxJws','DExik_CxhEr','DExw-Pdy8YS']
times=['16:09:06','17:26:05','19:30:00']
for x,code,t in zip(xs,codes,times):
    txt(ax,x,.695,t,14,INK,'bold','center')
    txt(ax,x,.653,code,10,MUT,ha='center')
rows=['48contadoallan','luis.lacombe','maxcardosobr','sandrabronzina','revistatimeline.tv']
ys=[.572,.492,.412,.332,.252]
rect(ax,.055,.37,.89,.245,'#DCEBE5')
for i,(h,y) in enumerate(zip(rows,ys)):
    txt(ax,.075,y,h,14,INK,'bold' if i<3 else 'normal')
    for j,x in enumerate(xs):
        if i<3:txt(ax,x,y,'●',22,TEAL,'bold','center')
        elif i==3:
            txt(ax,x,y,'● + C' if j<2 else '●',15,INK,'bold','center')
        else:txt(ax,x,y,'OWNER',12,RED,'bold','center')
txt(ax,.075,.182,'● Collaborator     C Separate recorded credit',12,MUT)
footer(ax,'Source: Bronzina-48.md (updated Dec 19, 2026)  •  Three archive rows + reported live bylines','The highlighted three rows are identical. All six permutations survive the observed owner assignments.')
save(fig,'01-bronzina-three-witnesses.png')

# Card 2: exact class partition
fig,ax=canvas()
header(ax,'BRONZINA ARCHIVE  /  FIXED-PUBLICATION AUTOMORPHISMS','Symmetry, counted exactly.','Equivalent handles are grouped by identical collaborator incidence on fixed publications.')
txt(ax,.055,.695,'ALL COLLABORATOR HANDLES',12,MUT,'bold')
txt(ax,.055,.625,'282',32,INK,'bold')
txt(ax,.055,.58,'232 singleton classes',13,MUT)
txt(ax,.37,.627,'22 pairs',20,TEAL,'bold')
txt(ax,.67,.627,'2 triples',20,RED,'bold')
txt(ax,.37,.566,'22 independent S₂ factors',11,MUT)
txt(ax,.67,.566,'2 independent S₃ factors',11,MUT)
txt(ax,.055,.503,'S₂²² × S₃²  =  order 150,994,944',22,INK,'bold')
line(ax,.055,.445,.945,.445,LIGHT,1.4)
txt(ax,.055,.399,'RECURRING HANDLES ONLY (AT LEAST 2 POSTS)',12,MUT,'bold')
txt(ax,.055,.321,'130',32,INK,'bold')
txt(ax,.055,.273,'125 singleton classes',13,MUT)
txt(ax,.37,.325,'1 pair',21,TEAL,'bold')
txt(ax,.67,.325,'1 triple',21,RED,'bold')
txt(ax,.37,.27,'2 permutations',12,MUT)
txt(ax,.67,.27,'6 permutations',12,MUT)
txt(ax,.055,.191,'S₂ × S₃  =  order 12',22,INK,'bold')
footer(ax,'Source: Bronzina-48.md  •  3,202 distinct archived publications, Oct 2014–Oct 2026','These are automorphism groups of recorded incidence, not counts of operators or automated accounts.')
save(fig,'02-bronzina-symmetry-counts.png')

# Card 3: 48 clarification
fig,ax=canvas()
header(ax,'BRONZINA ARCHIVE  /  THE LATTICE DISTINCTION','What does 48 mean?','Distinguish an account number, a finite symmetry subgroup and a lattice-ordered group.')
# three concise rows with title, explanation, and big focal formula
rbox(ax,.067,.54,.86,.145,WHITE,LIGHT)
txt(ax,.085,.64,'48contadoallan',18,INK,'bold')
txt(ax,.085,.59,'Profile’s own ordinal claim: “48ª conta.”',13,MUT)
txt(ax,.875,.613,'48',31,RED,'bold','right')
rbox(ax,.067,.32,.86,.145,WHITE,LIGHT)
txt(ax,.085,.42,'Order-48 subgroup',18,INK,'bold')
txt(ax,.085,.37,'One triple and any three disjoint pair classes; not uniquely determined.',12,MUT)
txt(ax,.895,.390,'6 × 2³ = 48',23,TEAL,'bold','right')
rbox(ax,.067,.147,.86,.12,'#E1EAE3')
txt(ax,.085,.234,'Lattice-ordered group',16,INK,'bold')
txt(ax,.085,.19,'Integer vectors, coordinatewise order; equal-row permutations preserve meet and join.',11,MUT)
txt(ax,.9,.235,'ℤⁿ',27,TEAL,'bold','right')
footer(ax,'Source: Bronzina-48.md  •  Sections “Where the lattice enters” and “Why 48 needs care”','The finite symmetry group is not itself a nontrivial lattice-ordered group.')
save(fig,'03-bronzina-48-and-lattice.png')
