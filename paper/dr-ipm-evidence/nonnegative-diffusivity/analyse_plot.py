from pathlib import Path
import os,json,hashlib
os.environ.setdefault('MPLCONFIGDIR','/tmp/mpl-nonnegative-diffusivity')
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import Normalize,LinearSegmentedColormap
from matplotlib.lines import Line2D
HERE=Path(__file__).resolve().parent
OUT=Path(os.environ.get('BBD_DATA_ROOT',HERE/'data'))
FIG=Path(os.environ.get('BBD_FIGURE_ROOT',HERE/'figures'));FIG.mkdir(parents=True,exist_ok=True)
COMPARISON=Path(os.environ.get('BBD_COMPARISON_FILE',OUT/'comparison.json'))
load=lambda stem:json.loads((OUT/(stem+'.json')).read_text())
stems=['ipm_signed_M63_N64','ipm_positive_M63_N64_robust']
arrays=[np.load(OUT/(s+'.npz')) for s in stems]
dr_signed='dr_signed_M63_N64'
options=[(f.stem,json.loads(f.read_text())) for f in OUT.glob('dr_positive_M63_N64*.json')]
dr_positive=min(options,key=lambda x:x[1]['action'])[0]
dr_stems=[dr_signed,dr_positive];drs=[np.load(OUT/(s+'.npz')) for s in dr_stems]
res=dict(selected_ipm=stems,selected_dr=dr_stems,comparisons=[],cost_bounds=[])
for ipm_stem,dr_stem,a,d in zip(stems,dr_stems,arrays,drs):
    ip=load(ipm_stem);dr=load(dr_stem);interval=load(ipm_stem+'_interval')
    assert np.array_equal(a['path'][[0,-1]],d['path'][[0,-1]])
    res['comparisons'].append(dict(nonnegative=ip['nonnegative'],ipm=ipm_stem,dr=dr_stem,
        ipm_action=ip['action'],dr_action=dr['action'],dr_relative_action_gap=(dr['action']-interval['D_lower'])/interval['D_lower'],
        density_max_time_L1=float(np.abs(a['path']-d['path']).mean(axis=1).max()),
        density_max_abs=float(np.abs(a['path']-d['path']).max()),diffusivity_max_abs=float(np.abs(a['kappa']-d['kappa']).max()),
        dr_iterations=dr['iterations'],dr_residual=dr['relative_residual'],dr_converged=dr['converged'],dr_beta=dr['beta'],dr_b=dr['b'],
        ipm_iterations=ip['iterations'],ipm_status=ip['status']))
for M,N in [(63,64),(127,128)]:
    suffix='' if M==63 else '_robust'
    sm=f'ipm_signed_M{M}_N{N}'+suffix;ps=f'ipm_positive_M{M}_N{N}_robust'
    sa=np.load(OUT/(sm+'.npz'));pa=np.load(OUT/(ps+'.npz'))
    assert np.array_equal(sa['path'][[0,-1]],pa['path'][[0,-1]])
    si=load(sm+'_interval');pi=load(ps+'_interval')
    res['cost_bounds'].append(dict(M=M,N=N,signed=si,positive=pi,
        ratio_lower=float(np.nextafter(pi['D_lower']/si['V_upper'],-np.inf)),
        ratio_upper=float(np.nextafter(pi['V_upper']/si['D_lower'],np.inf))))
# Convex-order pair of Section A4.9 with nonnegative momentum: IPM and an independent DR run (fourth row).
convex_stems=('ipm_positive_convex_M63_N64_robust','dr_positive_convex_M63_N64_beta10000000_b1')
ca,cd=(np.load(OUT/(stem+'.npz')) for stem in convex_stems)
assert np.array_equal(ca['path'][[0,-1]],cd['path'][[0,-1]])
cip,cdr=(load(stem) for stem in convex_stems)
# The same pair with signed momentum: IPM and an independent DR run with the DR parameters of the diffuse signed run
# (third row). Command: python3 experiment.py --method dr --endpoints convex
convex_signed_stems=('ipm_signed_convex_M63_N64_robust','dr_signed_convex_M63_N64')
cs,csd=(np.load(OUT/(stem+'.npz')) for stem in convex_signed_stems)
assert np.array_equal(cs['path'][[0,-1]],csd['path'][[0,-1]]) and np.array_equal(cs['path'][[0,-1]],ca['path'][[0,-1]])
csip,csdr=(load(stem) for stem in convex_signed_stems)
res['convex_signed_comparison']=dict(ipm=convex_signed_stems[0],dr=convex_signed_stems[1],ipm_action=csip['action'],
    dr_action=csdr['action'],density_max_time_L1=float(np.abs(cs['path']-csd['path']).mean(axis=1).max()),
    diffusivity_max_abs=float(np.abs(cs['kappa']-csd['kappa']).max()),dr_iterations=csdr['iterations'],
    dr_residual=csdr['relative_residual'],dr_converged=csdr['converged'],dr_beta=csdr['beta'],dr_b=csdr['b'],
    ipm_iterations=csip['iterations'],ipm_status=csip['status'],signed_diffusivity_min=float(cs['kappa'].min()),
    signed_diffusivity_max=float(cs['kappa'].max()),negative_nodes_per_cell=[int(n) for n in (cs['kappa']<0).sum(axis=1)])
argmax=[int(v) for v in np.unravel_index(ca['kappa'].argmax(),ca['kappa'].shape)]
res['convex_comparison']=dict(ipm=convex_stems[0],dr=convex_stems[1],ipm_action=cip['action'],dr_action=cdr['action'],
    density_max_time_L1=float(np.abs(ca['path']-cd['path']).mean(axis=1).max()),
    diffusivity_max_abs=float(np.abs(ca['kappa']-cd['kappa']).max()),dr_iterations=cdr['iterations'],
    dr_residual=cdr['relative_residual'],dr_converged=cdr['converged'],dr_beta=cdr['beta'],dr_b=cdr['b'],
    ipm_iterations=cip['iterations'],ipm_status=cip['status'],positive_diffusivity_max=float(ca['kappa'].max()),
    positive_diffusivity_argmax_cell_node=argmax,signed_diffusivity_min=float(cs['kappa'].min()))
M=63;N=64;xn=np.arange(M)/M;xp=np.arange(M+1)/M
# The text states that the maximum is attained in the last cell at the node (M-1)/(2M).
assert argmax==[N-1,(M-1)//2] and 2*((M-1)//2)==M-1 and cdr['converged']
# The text states that, in every cell, the signed diffusivity of the convex-order pair is negative exactly at the nodes
# farthest from (M-1)/(2M) and positive at the other nodes, and that its minimum is attained in the first cell at x=0
# and x=(M-1)/M. dist is 2M|x_i-(M-1)/(2M)|, an exact integer; the two nodes 0 and M-1 are equally far.
kappa_cs=cs['kappa'];negative=kappa_cs<0;dist=np.abs(2*np.arange(M)-M+1)
assert all(negative[j].any() and np.array_equal(negative[j],dist>=dist[negative[j]].min()) for j in range(N))
assert np.all(kappa_cs!=0)
# The text states that the signed momentum of least action gives sum_i kappa_i^j=0 in every cell (eq:geovalue),
# and that the DR diffusivities have the same sign as the IPM diffusivities at every node and in every cell.
assert np.abs(kappa_cs.sum(axis=1)).max()<=1e-6*np.abs(kappa_cs).sum(axis=1).min()
assert np.array_equal(np.sign(kappa_cs),np.sign(csd['kappa']))
assert all(np.isclose(kappa_cs[0,i],kappa_cs.min(),rtol=1e-12,atol=0) for i in (0,M-1)) and csdr['converged']
def sig3(x,up=False):
    e=int(np.floor(np.log10(abs(x))));m=x/10**e
    m=np.ceil(m*100-1e-9)/100 if up else round(m,2)
    if abs(m)>=10:m/=10;e+=1
    return f'{m:.2f}' if e==0 else f'{m:.2f}\\cdot10^{{{e}}}'
c=res['convex_comparison']
macros=['% Generated by paper/dr-ipm-evidence/nonnegative-diffusivity/analyse_plot.py',
    f"\\newcommand{{\\OrderConvexDRIterations}}{{{c['dr_iterations']}}}",
    f"\\newcommand{{\\OrderConvexIPMIterations}}{{{c['ipm_iterations']}}}",
    f"\\newcommand{{\\OrderConvexDRResidual}}{{{sig3(c['dr_residual'],up=True)}}}",
    f"\\newcommand{{\\OrderConvexDensityDifference}}{{{sig3(c['density_max_time_L1'])}}}",
    f"\\newcommand{{\\OrderConvexDiffusivityDifference}}{{{sig3(c['diffusivity_max_abs'],up=True)}}}",
    f"\\newcommand{{\\OrderConvexKappaMax}}{{{c['positive_diffusivity_max']:#.3g}}}",
    f"\\newcommand{{\\OrderConvexSignedKappaMin}}{{{c['signed_diffusivity_min']:#.3g}}}",
    f"\\newcommand{{\\OrderConvexMixture}}{{10^{{{round(np.log10(cip['mixture']))}}}}}"]
s=res['convex_signed_comparison']
macros+=[f"\\newcommand{{\\OrderConvexSignedDRIterations}}{{{s['dr_iterations']}}}",
    f"\\newcommand{{\\OrderConvexSignedIPMIterations}}{{{s['ipm_iterations']}}}",
    f"\\newcommand{{\\OrderConvexSignedDRResidual}}{{{sig3(s['dr_residual'],up=True)}}}",
    f"\\newcommand{{\\OrderConvexSignedDensityDifference}}{{{sig3(s['density_max_time_L1'])}}}"]
# The text states the selected uniform-mixture weights: 0 for the diffuse IPM runs and the signed convex-order run,
# a power of ten for the nonnegative convex-order run.
assert all(load(stem)['mixture']==0 for stem in stems) and csip['mixture']==0 and cip['mixture']>0
(OUT/'figure_macros.tex').write_text('\n'.join(macros)+'\n')
levels=np.arange(0,N+1,8)
plt.rcParams.update({'font.family':'serif','font.size':11,'mathtext.fontset':'cm','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
base=plt.get_cmap('plasma');cmap=LinearSegmentedColormap.from_list('path_times',base(np.linspace(.06,.88,256)))
field_base=plt.get_cmap('RdBu_r')
positive_cmap=LinearSegmentedColormap.from_list('positive_diffusivity',field_base(np.linspace(.5,1,256)))
xedges=(np.arange(M+2)-.5)/M;tedges=np.linspace(0,1,N+1);tmid=(np.arange(N)+.5)/N
# Rows: diffuse pair signed and m>=0, then convex-order pair signed and m>=0. The two signed maps use the same
# symmetric scale, so that white is zero; the x tick labels are drawn on the last row only.
rows=[(arrays[0],drs[0],'Diffuse, signed',True),(arrays[1],drs[1],r'Diffuse, $m\geq0$',False),
    (cs,csd,'Convex order, signed',True),(ca,cd,r'Convex order, $m\geq0$',False)]
ranges=[(-.06,.06),(0,.5),(-.06,.06),(0,.015)]
ticks=[[-.06,-.03,0,.03,.06],[0,.1,.2,.3,.4,.5],[-.06,-.03,0,.03,.06],[0,.005,.01,.015]]
nrow=len(rows)
fig=plt.figure(figsize=(9,10.3),layout='constrained');density_axes=[]
gs=fig.add_gridspec(nrow+1,3,height_ratios=[1]*nrow+[.05],width_ratios=[1,1,.045],hspace=.06,wspace=.05)
for r,(a,d,name,signed) in enumerate(rows):
    last=r==nrow-1
    ax=fig.add_subplot(gs[r,0]);density_axes.append(ax)
    for j in levels:
        color=cmap(j/N);y=a['path'][j]
        ax.plot(xp,np.r_[y,y[0]],color=color,lw=1.5)
        ax.plot(xn[::4],d['path'][j,::4],linestyle='none',marker='o',ms=3,mec=color,mfc='none',mew=.7)
    ax.set(xlim=(0,1),ylim=(-.05,4.3),ylabel=r'Density $\nu^j$',xticks=[0,.25,.5,.75,1])
    ax.grid(alpha=.12);ax.set_title(f'({"aceg"[r]}) {name}: density')
    mp=fig.add_subplot(gs[r,1])
    field=np.c_[a['kappa'],a['kappa'][:,0]]
    norm=Normalize(*ranges[r])
    assert field.min()>=norm.vmin and field.max()<=norm.vmax
    artist=mp.pcolormesh(xedges,tedges,field,cmap=field_base if signed else positive_cmap,norm=norm,shading='flat',rasterized=True)
    mp.set(xlim=(0,1),ylim=(0,1),ylabel='Path time $t$',xticks=[0,.25,.5,.75,1],yticks=[0,.25,.5,.75,1])
    mp.set_title(f'({"bdfh"[r]}) {name}: diffusivity')
    if signed:
        mp.contour(xp,tmid,field,levels=[0],colors='black',linewidths=.85)
    for axis in (ax,mp):
        if last:axis.set_xlabel('$x$')
        else:axis.tick_params(labelbottom=False)
    bar=fig.colorbar(artist,cax=fig.add_subplot(gs[r,2]))
    bar.set_label(r'Diffusivity $\kappa$');bar.set_ticks(ticks[r])
cb=fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(0,1),cmap=cmap),cax=fig.add_subplot(gs[nrow,0]),orientation='horizontal')
cb.set_label('Path time $t$ (density curves)');cb.set_ticks([0,.25,.5,.75,1])
# The legend of the density curves sits in the empty upper right corner of panel (a), in the left column.
density_axes[0].legend(handles=[Line2D([0],[0],color='black',lw=1.5,label='IPM density'),Line2D([0],[0],color='black',ls='none',marker='o',ms=4,mfc='none',label='DR density')],loc='upper right',fontsize=10,handlelength=1.4,labelspacing=.3,borderaxespad=.2,frameon=False)
fig.savefig(FIG/'nonnegative_diffusivity.pdf',bbox_inches='tight')
fig.savefig(FIG/'nonnegative_diffusivity.png',dpi=180,bbox_inches='tight');plt.close(fig)
res['figure']=dict(density_indices=levels.tolist(),diffusivity_cell_indices=list(range(N)),diffusivity_representation='space-time maps, constant display-cell colors, no smoothing',time_colormap='plasma sampled on [0.06,0.88]',diffusivity_colormap='RdBu_r for the signed maps, positive half for the nonnegative maps',rows=['diffuse signed','diffuse nonnegative','convex-order signed','convex-order nonnegative'],diffusivity_ranges=[list(x) for x in ranges],zero_contour='signed IPM maps, linearly interpolated between samples',DR_marker_stride=4,periodic_closure=True,smoothing=False,figure_sha256=hashlib.sha256((FIG/'nonnegative_diffusivity.pdf').read_bytes()).hexdigest())
COMPARISON.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k!='cost_bounds'},indent=2))
print('Cost ratio bounds',[(x['M'],x['ratio_lower'],x['ratio_upper']) for x in res['cost_bounds']])
