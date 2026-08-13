import json

from prompt_engineering.cli import main


def test_render_command_is_offline_and_machine_readable(capsys) -> None:
    exit_code = main(["render", "--variant", "evidence-first", "--task", "Explain loops."])

    payload = json.loads(capsys.readouterr().out)
    assert exit_code == 0
    assert payload["variant_name"] == "evidence-first"
    assert payload["input"] == "Explain loops."


def test_variants_command_lists_catalog(capsys) -> None:
    exit_code = main(["variants"])

    output = capsys.readouterr().out
    assert exit_code == 0
    assert "baseline:" in output
    assert "evidence-first:" in output
