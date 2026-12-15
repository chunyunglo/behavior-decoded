# Behavior Decoded

理解人類行為，不靠故事，靠模型。

Understanding human behavior through models — the open simulations behind
[@human__behavior__decode](https://www.threads.com/@human__behavior__decode).

Traditional psychology explains behavior with questionnaires and verbal
theories. We take the computational route: write the behavior as a model,
run it, predict, and revise the model when it fails. Every simulation post
on the account is backed by code in this repository. Run it yourself,
change the parameters, see what breaks.

傳統心理學用問卷和文字理論解釋行為。我們走計算的進路：把行為寫成模型，
讓它跑、讓它預測，預測錯了就改模型。帳號上每一篇 simulation 貼文，
背後的程式都在這個 repo 裡，歡迎自己跑、改參數、看它什麼時候失效。

## Simulations

| File | Phenomenon | Result |
|---|---|---|
| `simulations/threshold_model.py` | Collective behavior tipping points (Granovetter threshold model) | Two populations with the same average threshold (0.25): uniform distribution cascades to 100% in 7 steps; concentrated distribution stalls at 1%. The shape of the distribution, not the average willingness, decides. |
| `simulations/schelling_model.py` | Residential segregation from mild preferences (Schelling model) | 810 agents, each satisfied with just 30% same-type neighbors: same-type neighbors rise from 49.5% to 75.0% in 9 rounds. Nobody demanded a majority; the collective outcome is not the average of individual attitudes. |

## Run

```sh
pip install numpy matplotlib
python3 simulations/threshold_model.py
python3 simulations/schelling_model.py
```
