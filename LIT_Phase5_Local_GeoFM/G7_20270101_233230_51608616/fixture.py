"""G7 text support and source-neutral 64D fixture. No real-source reader."""
import argparse
import hashlib
import itertools

import numpy as np
import torch
from torch import nn

from prepare import RIGHTS, digest, write_json, write_csv


def text_contract(root):
    def validate(support, valid_time, cell, simulated):
        if support not in {"POINT", "AREA", "ROUTE", "REGION", "UNKNOWN"}:
            raise ValueError("support")
        if support != "POINT" and cell is not None:
            raise ValueError("cannot hard assign non-point to cell")
        if not simulated or valid_time is None:
            raise ValueError("fixture requires explicit time or UNKNOWN and simulation flag")

    for support in ("POINT", "AREA", "ROUTE", "REGION", "UNKNOWN"):
        validate(support, "UNKNOWN", None, True)
    negatives = [("REGION", "UNKNOWN", 0, True), ("ROUTE", "UNKNOWN", 0, True),
                 ("AREA", "UNKNOWN", 0, True), ("POINT", None, None, True), ("POINT","UNKNOWN",None,False)]
    rejected = 0
    for args in negatives:
        try:
            validate(*args)
        except ValueError:
            rejected += 1
    assert rejected == len(negatives)
    write_json(root / "safe/G7_TEXT_SUPPORT_CONTRACT.json", dict(status="ARCHITECTURE_ONLY", training=RIGHTS,
               safe_fixture_positive=5, safe_fixture_rejected=rejected, encoder="DETERMINISTIC_SIMULATED_PLACEHOLDER_ONLY",
               features=["support_type_onehot", "valid_time_known", "missing", "source_class"],
               sources=[
                   dict(id="survey_txt", token_type="historical_record", source_class="private", support="POINT",
                        valid_time="UNKNOWN", assigned_reference_date="2006-06-30", prior_register_rows=1748, rights=RIGHTS),
                   dict(id="survey_xls", token_type="historical_record", source_class="private", support="UNKNOWN",
                        valid_time="UNKNOWN", prior_register_rows=1661, rights=RIGHTS),
                   dict(id="lexical_register", token_type="term_register", source_class="register_metadata", support="UNKNOWN",
                        valid_time="UNKNOWN", recorded_terms=49, recorded_series=16, denominator="UNKNOWN", rights=RIGHTS),
                   dict(id="Y06", token_type="dated_assertion", source_class="event_register", support=["REGION","ROUTE"],
                        valid_time="per dated 2015 event", events=2, assertions=12, web_publication="UNKNOWN", rights=RIGHTS)],
               uncertainty="Keep record counts and dates as provenance; no reconciliation, coordinates, original text or interpolation."))


class Encoder(nn.Module):
    def __init__(self):
        super().__init__()
        self.project = nn.ModuleList(nn.Linear(n, 64) for n in [4, 4, 4])
        self.encoder = nn.TransformerEncoder(nn.TransformerEncoderLayer(64, 4, 128, dropout=0., batch_first=True), 2,
                                             enable_nested_tensor=False)
        self.anchor = nn.Parameter(torch.zeros(1, 1, 64))
        self.readout = nn.Linear(64, 1)

    def forward(self, tokens, order):
        batch = tokens[0].size(0)
        blocks = [self.anchor.expand(batch, -1, -1)]
        blocks.extend(self.project[i](tokens[i]) for i in order)
        embedding = self.encoder(torch.cat(blocks, dim=1))[:, 0]
        return self.readout(embedding).squeeze(-1), embedding


def experiment(root, device, seed, batch, steps):
    torch.set_num_threads(2)
    gen = torch.Generator().manual_seed(seed)
    # Independent windows. Position embedded explicitly; values need not follow tensor order.
    centers = torch.arange(192)
    offsets = torch.tensor([-2., -1., 1., 2.])
    pos = centers[:, None] + offsets
    signal = lambda x: torch.sin(x / 15) + 0.4 * torch.cos(x / 5)
    observed = signal(pos) + .07 * torch.randn((192, 4), generator=gen)
    target = signal(centers)
    train = centers < 96
    test = centers >= 128
    purged = ~(train | test)
    assert purged.sum().item() == 32 and (pos[train].max() < pos[test].min()).item()
    assert steps >= 3 and steps % 3 == 0
    # Fixed independent normalization from train only. Predictions evaluated in raw target units.
    mean, std = observed[train].mean(), observed[train].std()
    natural = torch.stack([(observed-mean)/std, offsets.expand_as(observed)/2, torch.ones_like(observed), torch.zeros_like(observed)], -1)
    feature = torch.stack([torch.cos(centers/11), torch.sin(centers/11), torch.ones(192), torch.zeros(192)], -1)
    # Source-neutral region-scope token, one per fixture window, no pooling by shared ID.
    support = torch.zeros((192,1,4))
    support[:,0,1] = 1
    inputs = [natural.to(device), feature[:,None].to(device), support.to(device)]
    labels = target.to(device)
    samples = [torch.randint(0, int(train.sum()), (batch,), generator=gen).to(device) for _ in range(steps)]
    metrics = []
    max_permutation = 0.
    trained = []
    for mode in ("staged", "simultaneous"):
        torch.manual_seed(seed)
        model = Encoder().to(device)
        optimizer = torch.optim.AdamW(model.parameters(), lr=0.001)
        for step, ids in enumerate(samples):
            order = list(range(min(3, step // (steps//3) + 1))) if mode == "staged" else [0,1,2]
            y, embedding = model([x[ids] for x in inputs], order)
            assert embedding.shape == (batch, 64)
            loss = (y-labels[ids]).square().mean()
            optimizer.zero_grad()
            loss.backward()
            optimizer.step()
        model.eval()
        with torch.no_grad():
            held = [x[test] for x in inputs]
            y, anchor = model(held, [0,1,2])
            for permutation in itertools.permutations(range(3)):
                _, alternate = model(held, permutation)
                max_permutation = max(max_permutation, (anchor-alternate).abs().max().item())
            shuffled = [held[0].flip(1), held[1], held[2]]
            _, alternate = model(shuffled, [0,1,2])
            max_permutation = max(max_permutation, (anchor-alternate).abs().max().item())
            # Blind geometry: no held-out source values for either model; positional fixture context only.
            blind_inputs = [held[0].clone(), torch.zeros_like(held[1]), held[2]]
            blind_inputs[0][:,:,0] = 0.
            blind_inputs[0][:,:,2] = 0.
            blind, _ = model(blind_inputs, [0,1,2])
            for regime, prediction, baseline in (("within_heldout_window", y, observed[test].mean(1).to(device)),
                                                ("blind_heldout_region", blind, target[train].mean().to(device))):
                metrics.append(dict(mode=mode, regime=regime, heldout=int(test.sum()), optimizer_updates=steps,
                                    model_mse=(prediction-labels[test]).square().mean().item(),
                                    no_learning_mse=(baseline-labels[test]).square().mean().item()))
        trained.append(model)
        assert all(torch.isfinite(p).all().item() for p in model.parameters())
    assert max_permutation < 2e-4
    # Changing embargo/held-out tensors cannot affect independent training windows.
    altered = [x.clone() for x in inputs]
    altered[0][~train] += 999
    with torch.no_grad():
        first, _ = trained[0]([x[train] for x in inputs], [0,1,2])
        second, _ = trained[0]([x[train] for x in altered], [0,1,2])
        assert torch.equal(first, second)
    safe = root / "safe"
    write_csv(safe / "G7_SYNTHETIC_COMPARISON.csv", metrics)
    write_json(safe / "G7_FIXTURE_QA.json", dict(status="SIMULATED", device=device, training_patches=int(train.sum()),
               heldout_patches=int(test.sum()), purged=int(purged.sum()), real_updates=0,
               component_count=3, embedding_dim=64, max_permutation_error=max_permutation,
               embargo_perturbation="PASS", equal_steps=steps,
               same_source_and_batch_fingerprints=digest(np.asarray(torch.cat([x.reshape(192,-1).cpu() for x in inputs], dim=1).tolist(), dtype="<f4").tobytes()),
               same_sampler_sha256=hashlib.sha256(np.asarray(torch.stack(samples).cpu().tolist(), dtype="<i8").tobytes()).hexdigest(),
               split_sha256=digest(np.asarray(torch.stack([train,test,purged]).tolist(), dtype=np.bool_).tobytes()),
               blind_protocol="Withheld values and object features; blocked fixture only. Blind input availability differs from training. No scientific inference.",
               train_only_scale=[mean.item(),std.item()]))


if __name__ == "__main__":
    from pathlib import Path
    p = argparse.ArgumentParser()
    p.add_argument("stage", choices=["text","fixture"])
    p.add_argument("run", type=Path)
    p.add_argument("--device", default="cpu")
    p.add_argument("--seed", type=int, default=42)
    p.add_argument("--batch", type=int, default=16)
    p.add_argument("--steps", type=int, default=60)
    a = p.parse_args()
    if a.stage == "text":
        text_contract(a.run)
    else:
        experiment(a.run,a.device,a.seed,a.batch,a.steps)
