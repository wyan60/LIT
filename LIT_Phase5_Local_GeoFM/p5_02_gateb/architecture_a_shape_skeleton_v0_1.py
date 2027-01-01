"""P5-02 Gate B preparation. Shape-only, synthetic tensors, NO training and NO data IO."""
from __future__ import annotations
from dataclasses import dataclass
from typing import Optional
import math
import torch
from torch import nn

@dataclass(frozen=True)
class ModelConfig:
    bands: int = 13
    dim: int = 64
    window: int = 16
    heads: int = 4
    layers: int = 2
    text_vocab: int = 1024
    text_max_length: int = 128

    def check(self):
        assert self.bands == 13
        assert self.dim in (64, 128)
        assert self.dim % self.heads == 0
        assert self.window > 0

class LocalGeoEncoder(nn.Module):
    """10m anchors; windowed attention, shifted-window pass and pooled context.
    This is a minimal functional skeleton, not a validated scientific model.
    """
    def __init__(self, config: ModelConfig):
        super().__init__()
        config.check()
        self.cfg = config
        self.project = nn.Linear(config.bands + 1, config.dim)
        self.blocks = nn.ModuleList([
            nn.TransformerEncoderLayer(
                d_model=config.dim, nhead=config.heads,
                dim_feedforward=config.dim * 4, dropout=0.0,
                batch_first=True, norm_first=True)
            for _ in range(config.layers)])
        self.fuse = nn.Linear(config.dim * 2, config.dim)
        self.out_norm = nn.LayerNorm(config.dim)

    def _window_pass(self, x: torch.Tensor, valid_cell: torch.Tensor, shift: int, layer: nn.Module):
        # B,H,W,D; pad the edges with a validity mask (no fabricated observations).
        B,H,W,D = x.shape
        S=self.cfg.window
        # Shift the partition origin with non-cyclic padding to avoid
        # information leakage from the opposite edge of the map.
        ph=(-H-shift)%S; pw=(-W-shift)%S
        xp=nn.functional.pad(x.permute(0,3,1,2),
                             (shift,pw,shift,ph)).permute(0,2,3,1)
        hp,wp=xp.shape[1:3]
        valid=nn.functional.pad(valid_cell,(shift,pw,shift,ph),value=False)
        tokens=xp.reshape(B,hp//S,S,wp//S,S,D).permute(0,1,3,2,4,5).reshape(-1,S*S,D)
        keys=valid.reshape(B,hp//S,S,wp//S,S).permute(0,1,3,2,4).reshape(-1,S*S)
        # Avoid all-masked attention NaNs with an inert sentinel token.
        empty=~keys.any(dim=1)
        if empty.any():
            keys=keys.clone();tokens=tokens.clone()
            keys[empty,0]=True;tokens[empty,0]=0
        y=layer(tokens,src_key_padding_mask=~keys)
        y=y.reshape(B,hp//S,wp//S,S,S,D).permute(0,1,3,2,4,5).reshape(B,hp,wp,D)
        return y[:,shift:shift+H,shift:shift+W,:]

    def forward(self, terrain: torch.Tensor, valid: torch.Tensor):
        # terrain [B,H,W,13]; valid [B,H,W]. Inputs are not read from disk.
        if terrain.ndim != 4 or terrain.shape[-1] != self.cfg.bands:
            raise ValueError("Expected [B,H,W,13] terrain")
        if valid.shape != terrain.shape[:3]:
            raise ValueError("valid mask mismatch")
        terrain=torch.where(valid[...,None],torch.nan_to_num(terrain),torch.zeros_like(terrain))
        x=self.project(torch.cat([terrain,valid[...,None].to(terrain.dtype)],dim=-1))
        x=x*valid[...,None]
        for j,block in enumerate(self.blocks):
            x=self._window_pass(x,valid,0 if j%2==0 else self.cfg.window//2,block)
            x=x*valid[...,None]
        # Wider context: pooled, not equal to a true global Transformer block.
        pooled=nn.functional.avg_pool2d(
            x.permute(0,3,1,2),kernel_size=4,stride=4,ceil_mode=True)
        large=nn.functional.interpolate(pooled,size=x.shape[1:3],mode="nearest").permute(0,2,3,1)
        z=self.out_norm(self.fuse(torch.cat([x,large],dim=-1)))
        return z*valid[...,None]

class LocalTextEncoder(nn.Module):
    """Random-initialized text tower; pretrained models and knowledge teachers forbidden."""
    def __init__(self,cfg: ModelConfig):
        super().__init__()
        self.embed=nn.Embedding(cfg.text_vocab,cfg.dim,padding_idx=0)
        self.encoder=nn.TransformerEncoder(
            nn.TransformerEncoderLayer(d_model=cfg.dim,nhead=cfg.heads,
                dim_feedforward=cfg.dim*4,dropout=0.0,batch_first=True),
            num_layers=2)
        self.norm=nn.LayerNorm(cfg.dim)

    def forward(self,tokens:torch.Tensor):
        mask=tokens.eq(0)
        if mask.all(dim=1).any():
            raise ValueError("Empty text sequence not eligible")
        x=self.encoder(self.embed(tokens),src_key_padding_mask=mask)
        return nn.functional.normalize(self.norm(
            (x*(~mask)[...,None]).sum(1)/(~mask).sum(1,keepdim=True)),dim=-1)

def synthetic_shape_smoke():
    # Unit test only: random synthetic tensors are NOT local source data.
    torch.manual_seed(7)
    c=ModelConfig(window=4,layers=2,dim=64)
    model=LocalGeoEncoder(c).eval()
    terrain=torch.randn(1,9,11,13)
    valid=torch.ones(1,9,11,dtype=torch.bool);valid[:,2,3]=False
    with torch.no_grad():
        z=model(terrain,valid)
        q=LocalTextEncoder(c).eval()(torch.randint(1,256,(2,12)))
    assert tuple(z.shape)==(1,9,11,64)
    assert tuple(q.shape)==(2,64)
    assert z[0,2,3].abs().sum()==0
    assert torch.isfinite(z).all() and torch.isfinite(q).all()
    return {"spatial_shape":list(z.shape),"text_shape":list(q.shape),
            "masked_zero":True,"trained":False}

if __name__=="__main__":
    print(synthetic_shape_smoke())
