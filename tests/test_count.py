import pytest

from tally.count import count_lines


def test_each_input_file_gets_a_row_with_its_line_count(tmp_path):
    inputs = tmp_path / "inputs"
    inputs.mkdir()
    (inputs / "a.txt").write_text("one\ntwo\n", encoding="utf-8")
    target = count_lines(inputs, tmp_path / "outputs")
    assert target.read_text(encoding="utf-8") == "file,lines\na.txt,2\n"


def test_a_folder_with_no_input_stops_and_names_it(tmp_path):
    with pytest.raises(FileNotFoundError, match="No .txt file"):
        count_lines(tmp_path, tmp_path / "outputs")
