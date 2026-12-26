from tally.cli import main


def test_the_count_stage_writes_its_table(tmp_path):
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    (inputs / "a.txt").write_text("one\n", encoding="utf-8")
    outputs = tmp_path / "outputs"
    arguments = ["count", "--inputs", str(inputs), "--outputs", str(outputs)]
    assert main(arguments) == 0
    assert (outputs / "counts.csv").is_file()
