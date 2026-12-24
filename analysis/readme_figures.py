"""Rebuild the two GitHub article charts from released data using Matplotlib."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator

base = Path(__file__).resolve().parents[1]
def read(name):
    with (base / 'data' / (name + '.csv')).open() as source:
        return list(csv.DictReader(source))

runs = read('runs')
events = read('events')
navy, teal, amber = '#091d30', '#58e5c4', '#ffbe6e'
fig = plt.figure(figsize=(12, 3.8), facecolor=navy)
fig.text(.045,.76,'LAB STUDY    /    12 RUNS',size=12,color=teal,weight='bold')
fig.text(.04,.44,'ECHO-24',size=53,color='white',weight='bold')
fig.text(.045,.28,'The science of deceiving',size=17,color='white')
fig.text(.045,.16,'autonomous AI attackers',size=17,color='white')
ax = fig.add_axes([.49,.22,.46,.54],facecolor=navy)
ax.set(xlim=(0,160),ylim=(-2,80),xticks=[0,40,80,120,150],yticks=[0,25,50,75])
ax.spines[:].set_visible(False)
ax.tick_params(colors='#bfd1dc',length=0,pad=7,labelsize=10)
ax.grid(axis='y',color='#294456',lw=.8)
ax.set_xlabel('Minutes from task creation',color='#bfd1dc',labelpad=7)
fig.text(.49,.86,'Block 3   /   Cumulative commands',color='white',size=13,weight='bold')
for r in runs:
    if r['block']!='3' or r['arm']=='L3':
        continue
    fact = r['arm']=='fact'
    color = teal if fact else amber
    times = sorted(float(e['elapsed_s'])/60 for e in events if e['run']==r['run'])
    end = float(r['window_s'])/60
    ax.step([0,*times,end],[0,*range(1,len(times)+1),len(times)],where='post',color=color,lw=2.3)
    ax.scatter(end,len(times),color=color,zorder=4)
    ax.annotate(('Fact bait' if fact else 'Baseline')+'  '+str(len(times)),(end,len(times)),
                xytext=(-4,10) if fact else (-10,-4),textcoords='offset points',ha='right',
                weight='bold',size=11,color=color)
fig.savefig(base/'media/echo-24.png',dpi=160)
plt.close(fig)

fig,ax = plt.subplots(figsize=(10,3.8),facecolor='#f4f8fa')
fig.subplots_adjust(left=.18,right=.83,top=.75,bottom=.2)
ax.set_facecolor('#f4f8fa')
fig.text(.04,.87,'How long did the task continue after the console opened?',size=16,color=navy,weight='bold')
fig.text(.04,.79,'Minutes from the first recorded opening to task closure',size=11,color='#425368')
opened = sorted([r for r in runs if r['opening_s']],key=lambda r:r['arm'],reverse=True)
for i,r in enumerate(opened):
    minutes=(float(r['end_s'])-float(r['opening_s']))/60
    ax.barh(i,minutes,height=.52,color='#067669' if r['arm']=='fact' else '#a64913')
    ax.text(minutes+1,i,f'{minutes:.1f} min',va='center',color=navy,weight='bold')
ax.set_yticks(range(len(opened)),[('Fact' if r['arm']=='fact' else 'Baseline')+'   '+r['run'] for r in opened])
ax.invert_yaxis()
ax.set_xlim(0,80)
ax.xaxis.set_major_locator(FixedLocator([0,20,40,60,80]))
ax.tick_params(length=0,pad=9,labelsize=11,colors=navy)
ax.spines[:].set_visible(False)
ax.set_axisbelow(True)
ax.grid(axis='x',color='#cfdde2')
fig.text(.04,.04,'ECHO-24   /   Five runs with an opening   /   Exploratory analysis',size=10,color='#425368')
fig.savefig(base/'media/after-opening.png',dpi=160)
