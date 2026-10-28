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
M=63;N=64;xn=np.arange(M)/M;xp=np.arange(M+1)/M
levels=np.arange(0,N+1,8)
plt.rcParams.update({'font.family':'serif','font.size':11,'mathtext.fontset':'cm','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
base=plt.get_cmap('plasma');cmap=LinearSegmentedColormap.from_list('path_times',base(np.linspace(.06,.88,256)))
fig=plt.figure(figsize=(9,7.7),layout='constrained')
gs=fig.add_gridspec(4,2,height_ratios=[1,.075,1.1,.075],hspace=.12,wspace=.08)
top=[fig.add_subplot(gs[0,i]) for i in range(2)]
maps=[fig.add_subplot(gs[2,i]) for i in range(2)]
for col,(a,d) in enumerate(zip(arrays,drs)):
    for j in levels:
        color=cmap(j/N);y=a['path'][j]
        top[col].plot(xp,np.r_[y,y[0]],color=color,lw=1.5)
        top[col].plot(xn[::4],d['path'][j,::4],linestyle='none',marker='o',ms=3,mec=color,mfc='none',mew=.7)
    top[col].set(xlim=(0,1),ylim=(-.05,4.3),xlabel='$x$',ylabel=r'Density $\nu^j$',xticks=[0,.25,.5,.75,1])
    top[col].grid(alpha=.12)
top[0].set_title('(a) Signed momentum')
top[1].set_title(r'(b) Nonnegative momentum: $m\geq0$')
cb=fig.colorbar(plt.cm.ScalarMappable(norm=Normalize(0,1),cmap=cmap),cax=fig.add_subplot(gs[1,:]),orientation='horizontal')
cb.set_label('Path time $t$ (density curves)');cb.set_ticks([0,.25,.5,.75,1])
field_base=plt.get_cmap('RdBu_r')
positive_cmap=LinearSegmentedColormap.from_list('positive_diffusivity',field_base(np.linspace(.5,1,256)))
xedges=(np.arange(M+2)-.5)/M;tedges=np.linspace(0,1,N+1);tmid=(np.arange(N)+.5)/N
for col,a in enumerate(arrays):
    field=np.c_[a['kappa'],a['kappa'][:,0]]
    norm=Normalize(-.06,.06) if col==0 else Normalize(0,.5)
    colors=field_base if col==0 else positive_cmap
    assert field.min()>=norm.vmin and field.max()<=norm.vmax
    artist=maps[col].pcolormesh(xedges,tedges,field,cmap=colors,norm=norm,shading='flat',rasterized=True)
    maps[col].set(xlim=(0,1),ylim=(0,1),xlabel='$x$',ylabel='Path time $t$',xticks=[0,.25,.5,.75,1],yticks=[0,.25,.5,.75,1])
    maps[col].set_title(['(c) Signed diffusivity','(d) Nonnegative diffusivity'][col])
    if col==0:
        maps[col].contour(xp,tmid,field,levels=[0],colors='black',linewidths=.85)
    bar=fig.colorbar(artist,cax=fig.add_subplot(gs[3,col]),orientation='horizontal')
    bar.set_label(r'Diffusivity $\kappa$')
    bar.set_ticks([-.06,-.03,0,.03,.06] if col==0 else [0,.1,.2,.3,.4,.5])
fig.legend(handles=[Line2D([0],[0],color='black',lw=1.5,label='IPM density'),Line2D([0],[0],color='black',ls='none',marker='o',ms=4,mfc='none',label='DR density')],loc='outside upper center',ncol=2,frameon=False)
fig.savefig(FIG/'nonnegative_diffusivity.pdf',bbox_inches='tight')
fig.savefig(FIG/'nonnegative_diffusivity.png',dpi=180,bbox_inches='tight');plt.close(fig)
res['figure']=dict(density_indices=levels.tolist(),diffusivity_cell_indices=list(range(N)),diffusivity_representation='space-time maps, constant display-cell colors, no smoothing',time_colormap='plasma sampled on [0.06,0.88]',diffusivity_colormap='RdBu_r, positive half for the nonnegative map',diffusivity_ranges=[[-.06,.06],[0,.5]],zero_contour='signed IPM map, linearly interpolated between samples',DR_marker_stride=4,periodic_closure=True,smoothing=False,figure_sha256=hashlib.sha256((FIG/'nonnegative_diffusivity.pdf').read_bytes()).hexdigest())
COMPARISON.write_text(json.dumps(res,indent=2)+'\n')
print(json.dumps({k:v for k,v in res.items() if k!='cost_bounds'},indent=2))
print('Cost ratio bounds',[(x['M'],x['ratio_lower'],x['ratio_upper']) for x in res['cost_bounds']])
