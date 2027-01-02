"""Build a safe preflight return or a separate native-result report from receipts."""
import argparse
import base64
import csv
import hashlib
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.backends.backend_pdf import PdfPages
from matplotlib.font_manager import FontProperties
import markdown

parser=argparse.ArgumentParser()
parser.add_argument("--native",action="store_true")
args=parser.parse_args()
safe=Path(__file__).resolve().parent
run=safe.parent
target=run/"native_report" if args.native else safe
lock=json.loads((safe/"G20_PRE_EXECUTION_LOCK.json").read_text())
run_id=lock["run_id"]
def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

if args.native:
    source=run/"native_summary"
    result=json.loads((source/"G20_FROZEN_NUMBERS.json").read_text())
    assert result["native_session_sha256"]==sha(run/"restricted/NATIVE_SESSION.json")
    assert all(sha(source/n)==h for n,h in result["file_sha256"].items())
    target.mkdir(mode=0o700)
    for n in result["file_sha256"]:
        (target/n).write_bytes((source/n).read_bytes())
    name="G20_NATIVE_REPORT_JA"
    paired=result["paired"]
    labels=[p["fold"] for p in paired]
    result_text=[f"{p['fold']}｜有効ランク {p['rank_control']:.3f}→{p['rank_aux']:.3f}。raw MSE {p['raw_mse_cost']:+.1%}、scaled MSE {p['scaled_mse_cost']:+.1%}、raw MAE {p['raw_mae_cost']:+.1%}、scaled MAE {p['scaled_mae_cost']:+.1%}。" for p in paired]
    sections=[
      ("通常Mac MPSの実行と照合",[
          f"状態 {result['native']['status']}。補助条件の実更新 {result['native']['optimizer_updates']} 回、CONTROL新規更新0回。G12の通常Mac MPSと同じ初期化SHAおよび第1バッチ損失を通過したfoldのみ比較に含めた。",
          "対応する評価はG12 heldoutのみ。可視、GEO、全遮断の10バンド誤差、ランク・近傍・地形診断と対照値は同梱数表を参照する。"],
          "G20_NATIVE_TRADEOFF","図1｜完了foldのGEO再構成誤差の相対変化。"),
      ("GEOのトレードオフと科学的状態",[
          f"事前固定の判定 {result['descriptive_decision']}。",
          *result_text,
          "単一seed・重複する学習域での記述比較。補助損失は分散を直接変える目的であり、ランク差だけで地理的知識や景観精度を判定しない。G19の歴史的判定を維持。正式採用HOLD、景観分類精度NOT_TESTED。"
      ],None,None)
    ]
    manifest=result
else:
    name="G20_PREFLIGHT_REPORT_JA"
    sections=[
      ("固定した比較と実施範囲",[
          "G19の低ランク診断を継承し、64D・2層・4 headsの同一モデルでS2再構成MSEに表現分散補助項を加える。既存G12 CONTROLを使い、Q1・Q2・Q3で各60更新、合計180更新を通常Mac MPSで予定する。",
          "補助項はバッチの64D表現だけを読み取る。母分散に1e−4を加えて平方根を取り、標準偏差が1に満たない次元の不足量の二乗平均に0.01を掛ける。encoder出力と推論APIは維持。",
          "Q1は342/90、Q2は348/84、Q3は343/90中心（学習/heldout）。fold・パーティション・正規化・抽出順・カテゴリと実マスク・初期値の既存指紋を事前ロック。Q0投入は入口で拒否した。"
      ],"G20_FOLD_SUPPORT","図1｜G12の固定分割。新たな地点選定は実施対象外。"),
      ("事前検収と通常Macの実行ゲート",[
          "既存CONTROLの60更新ログ、チェックポイント、点順・ラベルおよびバンド別指標を照合。既存の第1学習バッチS2 MSEはQ1 1.118457556、Q2 0.974238575、Q3 1.674631476。",
          "通常Mac MPSで同一初期値のSHA、GEOのS2遮断とBLINDの全遮断、実マスク指紋、第1バッチS2 MSEを検収する。過去のforward配列は未保存のため、当時のスカラー損失と照合し、今回のforward指紋を別途記録する。",
          "NumPyの定数入力検査で補助損失0.9801、有限でゼロの勾配を確認した。微小摂動の有限差分検査も通過。MPSの自動微分検査は本番ゲートに組み込んだ。",
          "CodexでPyTorch import時にXbyak Error 11。MPS推論・学習0。通常Macターミナル待ち。初期値または第1損失が不一致のfoldはHOLD_UNPAIRED_CONTROLとし、CONTROLの別学習に切り替えない。"
      ],None,None),
      ("回収と科学的成功条件",[
          "固定ランナーは通常Mac MPSでネイティブ記録を作り、実行完了後、既存CONTROLとの対応比較をnative_summaryに自動回収する。次の保存工程はここに凍結された数表と実行証跡を使用する。",
          "GEO有効ランクが2/3 fold以上で上昇し、各foldでrawとscaledのMSE悪化がいずれも5%以内なら、事前固定の候補判定。MAE、PC1、近傍と地形関連の悪化も記録し、候補判定にかかわらず全foldの実測値を保存する。",
          "単一seed、既往探索地域、fold学習領域の重複がある。独立景観境界なし、分類精度NOT_TESTED。G19の目標原因識別保留を維持。Knowledge Core照合は結果の凍結後に限り、今回の事前検収では未実施。"
      ],None,None)]
    manifest=dict(run_id=run_id,release="preflight",status="PREFLIGHT_CPU_PASS_NATIVE_PAIRING_REQUIRED",
                  G20_0="PASS_STATIC_AND_NUMPY_NATIVE_GATE_PENDING",G20_A="WAITING_FOR_NATIVE_TERMINAL_EXECUTION",
                  G20_B="NOT_RUN",new_control_updates=0,new_aux_updates=0,model_calls=0,
                  tested_folds=list(lock["folds"]),preregistration_sha256=lock["lock_sha256"]["G20_PREREGISTRATION.json"],
                  pre_execution_lock_sha256=sha(safe/"G20_PRE_EXECUTION_LOCK.json"),runtime_probe=lock["runtime_probe"],
                  independent_boundary="INDEPENDENT_REFERENCE_UNAVAILABLE",landscape_accuracy="NOT_TESTED",
                  science_adoption="HOLD",post_native_recovery="AUTO_LOCAL_SUMMARY",
                  archive_status="SEPARATE_REMOTE_READBACK_RECEIPT")

figname=sections[0][2]
fig,ax=plt.subplots(figsize=(7,2.7),layout="constrained")
if args.native:
    labels=[p["fold"] for p in paired]
    ax.bar([i-.16 for i in range(len(labels))],[p["raw_mse_cost"]*100 for p in paired],width=.32,label="Raw MSE",color="#167e77")
    ax.bar([i+.16 for i in range(len(labels))],[p["scaled_mse_cost"]*100 for p in paired],width=.32,label="Scaled MSE",color="#b56f41")
    ax.axhline(5,ls="--",color="#374e61",lw=.8)
    ax.set(xticks=range(len(labels)),xticklabels=labels,ylabel="GEO MSE change (%)")
else:
    folds=lock["folds"]
    first=ax.barh(range(3),[r["train"] for r in folds.values()],label="Training",color="#167e77")
    second=ax.barh(range(3),[r["heldout"] for r in folds.values()],left=[r["train"] for r in folds.values()],label="Heldout",color="#b56f41")
    for bars in (first,second):
        ax.bar_label(bars,label_type="center",color="white",fontweight="bold")
    ax.set(yticks=range(3),yticklabels=list(folds),xlabel="Fixed support-qualified centers",xlim=(0,480))
    ax.invert_yaxis()
ax.spines[["top","right"]].set_visible(False)
ax.legend(frameon=False,ncol=2,loc="upper center",bbox_to_anchor=(.5,1.18))
fig.savefig(target/(figname+".png"),dpi=125)
fig.savefig(target/(figname+".svg"))
plt.close(fig)
md=f"# G20｜学習目的のみを変更する統制実験\n\nRun `{run_id}`\n"
for heading,paras,n,cap in sections:
    md+="\n## "+heading+"\n\n"+"\n\n".join(paras)+"\n"
    if n:
        md+=f"\n![{cap}]({n}.png)\n\n{cap}\n"
if not args.native:
    md+=f'\n## 通常Macターミナル\n\n```bash\n/bin/bash "$HOME/LIT/LIT_Phase5_G20_Runs/{run_id}/safe/run_g20_native.sh"\n```\n'
(target/(name+".md")).write_text(md)
inline=target/(figname+".png")
img=inline.read_bytes()
html=markdown.markdown(md,extensions=["fenced_code"]).replace(
    f'src="{figname}.png"', 'src="data:image/png;base64,'+base64.b64encode(img).decode()+
    f'" data-source-sha256="{sha(inline)}"')
(target/(name+".html")).write_text("""<!doctype html><html lang="ja"><meta charset="utf-8">
<title>G20 学習目的の統制実験</title><meta name="viewport" content="width=device-width,initial-scale=1">
<style>body{background:#edf6f2;color:#163344;font:16px/1.85 system-ui}main{max-width:800px;margin:2rem auto;padding:2rem;background:white}
h1,h2{color:#006965}img{max-width:100%}pre{white-space:pre-wrap}</style><main>"""+html+"</main></html>\n")
font=FontProperties(fname="/System/Library/Fonts/Supplemental/Arial Unicode.ttf")
matplotlib.rcParams["pdf.fonttype"]=42
with PdfPages(target/(name+".pdf"),metadata={"Title":"G20 controlled objective trial","Subject":run_id}) as pdf:
    for i,(heading,paras,n,cap) in enumerate(sections,1):
        fig=plt.figure(figsize=(8.27,11.69))
        fig.text(.09,.952,"LIT Phase5  /  G20",color="#167e77",fontsize=12)
        fig.text(.09,.902,heading,fontproperties=font,fontsize=22,color="#163344")
        fig.text(.09,.868,run_id,fontsize=9)
        y=.824
        for text in paras:
            line="";width=0
            for ch in text:
                v=1 if ord(ch)<128 else 2
                if width+v>72:
                    fig.text(.09,y,line,fontproperties=font,fontsize=11);y-=.024;line="";width=0
                line+=ch;width+=v
            fig.text(.09,y,line,fontproperties=font,fontsize=11)
            y-=.044
        if n:
            ax=fig.add_axes([.09,.12,.82,.26])
            ax.imshow(plt.imread(inline));ax.axis("off")
            fig.text(.09,.108,cap,fontproperties=font,fontsize=9)
        fig.text(.91,.052,f"{i} / {len(sections)}",ha="right",fontsize=9)
        pdf.savefig(fig)
        plt.close(fig)
(target/"G20_RUN_MANIFEST.json").write_text(json.dumps(manifest,indent=2,ensure_ascii=False)+"\n")
