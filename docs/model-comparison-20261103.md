# Local model comparison — 3 November 2026

This is a completed comparison using real local Ollama responses, captured with the project's current production prompt and source validation. All six inputs are **synthetic**; no live scan, exploit attempt, NVD lookup or private report processing was performed. The application's default remains **llama3.2:3b**.

## Main result

Across this balanced six-case workload, **qwen2.5:3b** had the lowest median usable response time (11.44 s). Llama 3.2's median was 16.80 s. **qwen2.5:3b** selected the reviewed alternative most often (49.4% of eligible lines). These are separate criteria: selecting more alternatives does not demonstrate better factual reasoning or reader comprehension. There were **0 timeouts** and **0 records with rejected fields** among completed validated responses.

| Model | Usable / attempts | Median response (s) | Median JSON parse (ms) | Median validation (ms) | Reviewed alternative selection |
| --- | --- | --- | --- | --- | --- |
| llama3.2:3b | 18/18 | 16.80 | 0.054 | 0.431 | 47.0% |
| qwen2.5:3b | 18/18 | 11.44 | 0.043 | 0.310 | 49.4% |
| gemma2:2b | 18/18 | 12.60 | 0.046 | 0.305 | 13.3% |

Response time is the complete non-streaming local HTTP request, including prompt processing and generation. JSON parse is Pydantic parsing of the returned explanation string; source validation checks exact reviewed choices and invokes the production record builder. These figures are medians over successful trials; failures remain in the denominator and are listed below. The workload includes each case three times per model, so the aggregate is specific to this workload mix.

## Per-case response time

Each cell gives median seconds (minimum–maximum), followed by successful attempts out of three. Empty or incomplete reports are included because a useful model must preserve uncertainty rather than invent a clean security result.

| Synthetic case | llama3.2:3b | qwen2.5:3b | gemma2:2b |
| --- | --- | --- | --- |
| telnet | 16.40 (15.64–24.15); 3/3 | 10.35 (10.31–10.39); 3/3 | 12.31 (12.18–12.71); 3/3 |
| http | 16.83 (16.77–17.61); 3/3 | 11.48 (11.39–11.53); 3/3 | 13.23 (13.09–13.88); 3/3 |
| zero_findings | 7.12 (6.17–25.67); 3/3 | 4.75 (3.87–4.92); 3/3 | 4.50 (4.50–5.46); 3/3 |
| no_responders | 6.70 (6.63–7.09); 3/3 | 4.83 (4.83–22.13); 3/3 | 5.07 (4.91–5.15); 3/3 |
| incomplete | 16.87 (15.84–19.44); 3/3 | 11.73 (11.52–11.83); 3/3 | 12.97 (12.50–26.26); 3/3 |
| deep_smb | 42.43 (40.17–56.59); 3/3 | 25.14 (25.13–25.54); 3/3 | 34.04 (33.11–34.12); 3/3 |

Cases: `telnet` and `http` contain an observed service plus rule-based finding; `zero_findings` has a device with no triggered findings; `no_responders` has no responding devices; `incomplete` includes an unfinished host check; `deep_smb` includes SMB findings R05, R08 and R09. All include the production report overview. The maximum batch has four explanations, below the application's six-item batch limit.

## Validation, wording selection and fallback

| Model | Parse passes /18 | Source-valid batches /18 | Timeouts | AI wording records | Original retained records | Rejected records |
| --- | --- | --- | --- | --- | --- | --- |
| llama3.2:3b | 18 | 18 | 0 | 36 | 0 | 0 |
| qwen2.5:3b | 18 | 18 | 0 | 36 | 0 | 0 |
| gemma2:2b | 18 | 18 | 0 | 21 | 15 | 0 |

An AI wording record has at least one accepted changed field. An original-retained record is the application's `not_simpler` outcome: safe original wording was kept, rather than an inference or parsing failure. A changed record can still retain original wording in other fields. Alternative selection counts individual eligible lines, including ordered list entries, rather than whole explanations. Its denominator only covers successful responses. No reader ratings, accuracy scores, F1 values or subjective quality scores have been invented.

### Observed wording differences

**telnet — meaning** (first measured repetition):

- **llama3.2:3b:** This device has a feature called Telnet. It is an older way to control the device from another computer on your local network.
- **qwen2.5:3b:** This device offers an older remote-control service called Telnet on your local network.
- **gemma2:2b:** This device offers an older remote-control service called Telnet on your local network.

**http — meaning** (first measured repetition):

- **llama3.2:3b:** This device has a web page you can reach from your local network. It answered using HTTP, a type of web connection.
- **qwen2.5:3b:** This device has a web page you can reach from your local network. It answered using HTTP, a type of web connection.
- **gemma2:2b:** This device offers a web page over HTTP on your local network.

**zero_findings — why_it_matters** (first measured repetition):

- **llama3.2:3b:** There are 0 items to review. These are observations to check, not proof of a break-in.
- **qwen2.5:3b:** The selected rules produced 0 findings for review.
- **gemma2:2b:** The selected rules produced 0 findings for review.

**no_responders — meaning** (first measured repetition):

- **llama3.2:3b:** The scan saved results for 0 devices. It found 0 services accepting requests. A service is a device feature that other devices can contact, such as file sharing.
- **qwen2.5:3b:** The scan saved results for 0 devices. It found 0 services accepting requests. A service is a device feature that other devices can contact, such as file sharing.
- **gemma2:2b:** Recorded results for 0 devices and 0 open services in the selected checks.

**incomplete — meaning** (first measured repetition):

- **llama3.2:3b:** Recorded results for 1 device and 1 open service in the selected checks.
- **qwen2.5:3b:** The scan saved results for 1 device. It found 1 service accepting requests. A service is a device feature that other devices can contact, such as file sharing.
- **gemma2:2b:** The scan saved results for 1 device. It found 1 service accepting requests. A service is a device feature that other devices can contact, such as file sharing.

**deep_smb — meaning** (first measured repetition):

- **llama3.2:3b:** This device has a feature for sharing files with other devices on your local network.
- **qwen2.5:3b:** This device has a feature for sharing files with other devices on your local network.
- **gemma2:2b:** This device offers a file-sharing connection on your local network.


All returned choices must pass the reviewed-choice check. A difference between these accepted sentences shows a wording-selection preference, rather than discovery of a new security fact. Complete first-run differences and trial IDs are retained in `observed-output-differences.json`.

### Repeated-output stability

Number of distinct complete outputs among successful repetitions (1 means identical across those repetitions):

| Case | llama3.2:3b | qwen2.5:3b | gemma2:2b |
| --- | --- | --- | --- |
| telnet | 1 | 1 | 1 |
| http | 1 | 1 | 1 |
| zero_findings | 1 | 1 | 1 |
| no_responders | 1 | 1 | 1 |
| incomplete | 1 | 1 | 1 |
| deep_smb | 1 | 1 | 1 |

Temperature 0 and a fixed seed intentionally limit sampling variation. Three repetitions support descriptive timing comparisons, not population-level confidence intervals or a claim of statistical significance.

## Deterministic reviewed-wording baseline

The application already holds the reviewed alternatives. A no-model comparator selected the last reviewed choice for every line and passed the same structured parsing and production source validation. Its times include selection, JSON serialisation, parsing and validation, measured after inference, with 100 repetitions per case after one discarded first run. It performs no inference or HTTP call.

| Case | Median complete baseline (ms) | Validation passed |
| --- | --- | --- |
| telnet | 0.201 | True |
| http | 0.204 | True |
| zero_findings | 0.095 | True |
| no_responders | 0.098 | True |
| incomplete | 0.224 | True |
| deep_smb | 0.432 | True |

This baseline can achieve 100% alternative selection by construction. Therefore the model's contribution in this implementation is choosing between approved sentences, while the rules, reviewed alternatives and validators supply most of the factual safety. If deterministic reviewed text meets the project's usability needs, it offers a substantially cheaper implementation. A reading study would be needed to establish whether model-selected combinations provide a meaningful benefit.

## Separating loading, generation and data parsing

| Model | Median preload HTTP (s) | Three observed preload times (s) |
| --- | --- | --- |
| llama3.2:3b | 6.82 | 0.01, 6.82, 7.02 |
| qwen2.5:3b | 6.42 | 8.48, 6.42, 5.90 |
| gemma2:2b | 6.04 | 8.41, 6.04, 5.98 |

Preloading uses the production no-prompt load endpoint. These are observed load attempts, **not guaranteed cold-start disk timings**: the baseline model may already be resident, Ollama can reuse memory, and the OS file cache is uncontrolled. A separate unmeasured generation warm-up precedes each measured six-case block. Download time is excluded. Server-reported nanosecond load/prompt/generation durations and token counts are retained per trial, alongside client wall time; token throughput is diagnostic because different tokenisers do not give a common unit of text quality.

Residency snapshots were captured after preload, before generation options could alter the context allocation. They are not peak-memory measurements during the 8,192-token-context workload. Peak RAM/VRAM consumption was not profiled. The installed-size table reports files on disk.

The following server diagnostics are medians across successful measured requests. Prompt counts can reflect reusable prompt context; token counts and rates are model-specific and should not be treated as comparable amounts of user-visible meaning.

| Model | Prompt tokens | Prompt time (s) | Output tokens | Generation (s) | Output tokens/s |
| --- | --- | --- | --- | --- | --- |
| llama3.2:3b | 844 | 1.95 | 392 | 14.11 | 28.22 |
| qwen2.5:3b | 840 | 1.94 | 404 | 8.79 | 45.95 |
| gemma2:2b | 864 | 1.61 | 419 | 10.86 | 39.33 |

The following independent saved-file baseline reads the supplied synthetic XML, uses `parse_host`, then invokes the rule engine (100 repetitions, first discarded). It is identical for every model:

| Fixture | XML bytes | Read (ms) | XML parse (ms) | Rules (ms) |
| --- | --- | --- | --- | --- |
| light | 965 | 0.102 | 0.312 | 0.093 |
| deep | 539 | 0.099 | 0.199 | 0.052 |

Nmap produces XML, which the application parses into validated device/service records and findings. The model then selects explanations from those saved facts. Changing the model does not change the Nmap scan, XML parser or rule evaluation. The XML table measures local cached-file work, **not live network retrieval or scanner runtime**. JSON persistence and report-page rendering were not timed here.

## Reproducible method and environment

- 3 models × 6 fixed cases × 3 measured repetitions = **54 real requests**; nine generation warm-ups are excluded.
- Same production prompt version **4.4.1**, source-bound output schema, identical case payload/hash, and options `{"num_ctx": 8192, "seed": 42, "temperature": 0}` for all models. The explicit seed and 8,192-token context are benchmark controls; the application normally leaves those two settings to Ollama defaults.
- Each model has exclusive benchmark request ownership. Model order rotates across rounds; case order is shuffled with seed 42 + round and shared by all models in that round. Only one measured request is in flight.
- 60-second wall deadline; no benchmark retry. Production can retry rejected or failed output, so these are **single-attempt provider measurements**, not full queued report preparation times. Excludes application queue waits, cache hits and persisted-report writes.
- Windows 11, Python 3.14.2, Ollama 0.34.2; CPU: Intel(R) Core(TM) i5-10300H CPU @ 2.50GHz; RAM: 15.9 GiB; GPU query: GeForce GTX 1650, 4096 MiB, 462.30. Residency snapshots contain model and VRAM sizes. This was a normal desktop session, not a dedicated performance lab; UI checks overlapped part of the first round.
- Source base: `72b717f49c7d4cfc5d5d5cac0e9e0fbaf2cf6676`. Exact prompt and rule files listed in the protocol are SHA-256 recorded; unchanged during inference: **True**. The separate address-timestamp UI change is included in `source-changes/`; it does not alter the benchmarked AI path.

| Installed tag | Reported parameters | Quantisation | Installed file size | Digest prefix |
| --- | --- | --- | --- | --- |
| llama3.2:3b | 3.2B | Q4_K_M | 2.02 GB | a80c4f17acd5 |
| qwen2.5:3b | 3.1B | Q4_K_M | 1.93 GB | 357c53fb659c |
| gemma2:2b | 2.6B | Q4_0 | 1.63 GB | 8ccf136fdd52 |

Tags can change, so use the full digests in `installed-models.json` when citing this experiment. Capacity and quantisation differ: this compares practical local model deployments, not model families under equal parameter counts or equal precision. Registry specifications: [Llama 3.2 3B](https://ollama.com/library/llama3.2:3b), [Qwen 2.5 3B](https://ollama.com/library/qwen2.5:3b), [Gemma 2 2B](https://ollama.com/library/gemma2:2b). Timing-field definitions: [Ollama chat API](https://docs.ollama.com/api/chat).

## Critical evaluation and project decision

The evidence supports a task-specific comparison of latency, output conformance, repeatability and use of reviewed wording on this machine. It does **not** support a general security-accuracy ranking. The deterministic assessment engine fixes findings and severity before model processing, and the schema limits the output space. A high validation pass rate consequently reflects the complete constrained pipeline, not independent proof that a model reasons correctly about vulnerabilities.

The speed result should be considered alongside successful-response rate and preserved uncertainty in the no-response and unfinished cases. Larger batches approach the application's deadline more closely than empty-report overviews. With only three repetitions and a small synthetic corpus, the results should be described as exploratory controlled measurements. CPU/GPU contention, thermal state, model loading, tokenisation, differing quantisation and different output lengths can affect latency. The first-round overlap with UI checks is retained as a limitation; per-round raw measurements allow a later dedicated rerun.

The four-explanation Deep case illustrates deadline headroom: llama3.2:3b: 42.43 s (70.7% of the 60-second request deadline); qwen2.5:3b: 25.14 s (41.9% of the 60-second request deadline); gemma2:2b: 34.04 s (56.7% of the 60-second request deadline). The application can request up to six explanations in a batch, which was not tested here; six-item latency and full-report retry behaviour must be measured before claiming that every report will meet the deadline. A smaller batch or faster deployment is a candidate improvement, with its total report time and retry cost still to be evaluated.

Llama's slowest Deep response was 56.59 s, consuming 94.3% of the deadline. All measured requests finished within the limit, but that worst observed case leaves less headroom than the median suggests.

As a declared sensitivity check, the following shows the same aggregate restricted to rounds two and three, after UI test execution ended. All three rounds remain in the primary results above; no measured failure or slow trial was removed from them.

| Model | All-round median (s) | Rounds 2–3 median (s) | Later successful trials |
| --- | --- | --- | --- |
| llama3.2:3b | 16.80 | 16.59 | 12 |
| qwen2.5:3b | 11.44 | 10.94 | 12 |
| gemma2:2b | 12.60 | 12.84 | 12 |

Prompt/KV cache reuse within Ollama was retained, and the same small corpus is repeated. Every request performed real inference, but this is not an independent, unseen-prompt latency estimate. Performance on new reports with less reusable context may differ.

Keep Llama 3.2 as the default until the desired wording and latency trade-off has been reviewed. qwen2.5:3b is the latency candidate on this measured workload; qwen2.5:3b is the reviewed-alternative selection candidate. Where they differ, neither metric by itself establishes a better user outcome. Include the no-model reviewed baseline when justifying whether local inference is worth its runtime and memory cost. The next stronger evaluation is a larger held-out set plus blinded non-technical reader ratings for comprehension, action clarity and appropriate uncertainty, with identical hardware/context and a quiet machine.

## Dissertation-ready wording

“A local comparison evaluated Llama 3.2 3B, Qwen 2.5 3B and Gemma 2 2B using six synthetic report scenarios and three repetitions per model. qwen2.5:3b achieved the lowest median response time (11.44 s), while qwen2.5:3b selected the reviewed alternative most often (49.4% of eligible lines). The comparison measured complete response latency, structured parsing and source-bound validation separately. Since findings and approved wording were supplied by deterministic application components, these results evaluate constrained explanation selection rather than vulnerability-detection accuracy, and they do not replace a reader-comprehension study.”

## Evidence and reproduction

- `trials/`: every measured raw Ollama envelope and its metrics, including failures.
- `warmups/`: preloads, excluded warm-up inference and residency snapshots.
- `cases/`: frozen synthetic payloads, hashes and exact request templates. The explicitly named preparation-only original choices are **not measured model results**.
- `model-metadata/`, `installed-models.json`, `hardware.json`, `environment.json`: exact local environment.
- `summary.json`, `observed-output-differences.json`, `deterministic-reviewed-baseline.json`, `xml-pipeline-baseline.json`: machine-readable comparisons.
- `run_model_comparison.py` and `finish_model_comparison.py`: retained scripts. They use absolute source/workspace paths at the top; change those for another machine. An existing output directory resumes completed trial IDs; use a fresh directory for a genuinely new experiment rather than mixing new runs with these.
- `address-timestamp-tests.xml`: 38 Python checks passed; 23 JavaScript checks and Ruff passed. `address-timestamp-browser.xml` retains the blocked browser check (Windows named-pipe access denied). No visual-browser pass is claimed.
