# Offline service comparison

See the complete [HTML report](report.html), the [source notes](inputs/source-notes.md), and the [analysis](analysis.md). Open `report.html` locally in a browser; the report has no remote scripts, fonts, images, embeds, or network dependencies. GitHub may show HTML source rather than render it, so download/open the file for the reading experience.

This is a **synthetic demonstration**, not a claim about actual UK demand, prices, interviews, or revenue. The original workshop exercise was chosen to show how counterevidence and resource constraints change a decision.

![Preview of the synthetic offline decision report](preview.png)

## Try it

1. Install the skill using the [repository instructions](../../README.md#install).
2. Open a separate writable workspace. Copy the [prompt](prompt.md), replacing its example-directory placeholder with the real local path.
3. Let the agent read only the supplied notes and produce its own `.market/research/<research-id>/report.html` there.
4. Compare the reasoning with the reference report; exact wording, layout, and priority can differ if supported. Do not feed the reference answer to a blind evaluation.

No web access, account, role library, other skill, or paid research service is needed for this example. Your agent client may still have its own service requirements/costs.

## What the example teaches

- **S1:** repeated rewriting persists despite a free template. This supports investigating residual work, not measured time savings or payment.
- **S2:** weekly updates are requested, but the board already works. This is counterevidence against replacing a sufficient solution.
- **S3:** one-time and monthly offers have different billing periods. Neither is a verified sale or a profit comparison.
- **Capacity:** three hours/week is a hard supplied constraint. Unknown task durations prevent invented client capacity and forecasts.

Read the report's decision and substitutes together. Its preference for finite onboarding exploration is conditional; a different supported choice is possible if it faithfully handles the same counterevidence and uncertainty. Source IDs link to the exact supplied notes rather than fabricated public URLs. The conditional content-mechanism section is omitted because no audiovisual case analysis is requested.

Use the [evaluation guide](../../evals/README.md) for outcome-based review. See the [compatibility guide](../../docs/compatibility.md) for supported scope; execution logs stay in private maintenance records.
