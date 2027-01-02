"""Architecture mirrored from the pinned G10 model; no training side effects."""
import torch
from torch import nn

class Encoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.proj=nn.Linear(36,64)
        self.type_embed=nn.Embedding(5,64)
        self.query=nn.Parameter(torch.zeros(1,1,64))
        layer=nn.TransformerEncoderLayer(64,4,128,dropout=0.,batch_first=True)
        self.encoder=nn.TransformerEncoder(layer,2,enable_nested_tensor=False)
        self.output=nn.Linear(64,10)

    def forward(self,x,types,visible):
        z=self.proj(x)+self.type_embed(types)[None]
        z=torch.cat([self.query.expand(x.shape[0],1,64),z],dim=1)
        keep=torch.cat([torch.ones_like(visible[:,:1]),visible],dim=1)
        pooled=self.encoder(z,src_key_padding_mask=~keep)[:,0]
        return self.output(pooled),pooled
