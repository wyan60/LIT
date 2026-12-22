#!/usr/bin/env python3
"""Generate an anonymised figure from the three aggregate run JSONs."""
from pathlib import Path
import json
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.font_manager import FontProperties
p=Path(__file__).parent
a,b,c=[json.loads((p/n).read_text()) for n in ['anchored_ocr_aggregate.json','blind_ocr_aggregate.json','named_ocr_aggregate.json']]
plt.rcParams['font.family']='Noto Sans CJK JP'
plt.rcParams['svg.fonttype']='path'
fig,axes=plt.subplots(1,2,figsize=(11.5,4.6),gridspec_kw={'width_ratios':[1,1.7]})
for ax,title,labels,counts,n in [
 (axes[0],'公式注記位置あり：パイロット2\n（調整には不使用）',['未回転','固定補正'],[r['exact'] for r in a['holdout']],[r['n'] for r in a['holdout']]),
 (axes[1],'画像全体からOCR：道路先験情報なし',['旧RGB\n画像5枚','旧色抽出\n画像5枚','7方向OCR\n同じ5枚','固定7方向\n追加9枚'],[b['baseline_same_review_samples']['number_whitelist_rgb']['nearest_exact'],b['baseline_same_review_samples']['number_whitelist_chroma']['nearest_exact'],b['orientation_sweep_review']['nearest_exact'],c['orientation_sweep_review']['nearest_exact']],[25,25,25,c['orientation_sweep_review']['n_purposive_manual_labels']])
]:
  y=[100*k/m for k,m in zip(counts,n)]
  bars=ax.bar(range(len(y)),y,color=['#A0AEC0']*(len(y)-1)+['#278C93'],width=.63)
  if ax==axes[1]: bars[-2].set_color('#5279AB')
  for i,(v,k,m) in enumerate(zip(y,counts,n)):
    ax.annotate(f'{k}/{m}\n{v:.0f}%',(i,v),xytext=(0,6),textcoords='offset points',ha='center',fontsize=12,color='#23344D')
  ax.set_title(title,pad=14,fontsize=13,loc='left',weight='bold')
  ax.set_ylim(0,100); ax.set_yticks([0,20,40,60,80,100]); ax.set_xticks(range(len(labels)),labels)
  if ax==axes[0]: ax.set_ylabel('事前目読ラベルの文字完全一致率（%）',fontsize=10)
  ax.yaxis.grid(color='#D9E1E9',alpha=.7); ax.set_axisbelow(True)
  for s in ['top','right','left']: ax.spines[s].set_visible(False)
  ax.tick_params(axis='both',length=0)
fig.text(.055,.034,'選択標本のみ・地理的独立性未検証／追加9画像中、目読は3画像15件。道路対応・全面精度・価格採用は未承認。',fontsize=9,color='#41516B')
fig.subplots_adjust(left=.09,right=.98,top=.81,bottom=.22,wspace=.31)
fig.savefig(p/'ocr_review.svg',facecolor='white',metadata={'Title':'OCR review counts; purposive samples','Date':None})
fig.savefig(p/'ocr_review.png',dpi=150,facecolor='white',metadata={'Title':'OCR review counts; purposive samples'})
print('Wrote svg and png from aggregate JSON: ',p/'ocr_review.svg',p/'ocr_review.png')
