# Experiments

This directory holds reviewed, versioned experiment specifications. Generated responses, secrets,
and ad hoc local runs should not be committed.

The initial catalog currently lives in `src/prompt_engineering/catalog.py` so the executable and
tests share one definition. M1 will add a JSON schema and move durable comparisons here.

Each future experiment should record:

- an objective and falsifiable hypothesis;
- named prompt variants with a single intended difference;
- fixed cases and expectations;
- model and runtime controls;
- evaluator limitations;
- a link to results or a reproduction command.
